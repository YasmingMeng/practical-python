'''
Description: 
Date: 2026-12-10 00:56:31
LastEditTime: 2026-12-17 00:03:48
'''
from fastapi import FastAPI, Query, UploadFile, File, Form, HTTPException
from typing import Annotated
from pydantic import BaseModel, Field, ValidationError
from tempfile import TemporaryDirectory
from pathlib import Path
import shutil
import logging
from uuid import uuid4
from script.analysis_models import AnalysisRequest
from service.analysis import analyze_csv
from script.analysis_models import AnalysisResponse
from script.jsonWriter import write_json

app = FastAPI(
    title="Data Analysis Service",
    description="AI 数据自动化分析服务",
    version="0.1.0"
)
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class HealthResponse(BaseModel):
    status: str

class VersionResponse(BaseModel):
    name: str
    description: str
    version: str

class AnalysisConfigRequest(BaseModel):
    chunk_size: int = Field(default=500, description="CSV分块大小", ge=1, le=10000)

class AnalysisConfigResponse(BaseModel):
    chunk_size: int = Field(description="CSV分块大小", ge=1, le=10000)

class FormAnalysisResponse(BaseModel):
    file_name: str | None = None
    chunk_size: int
    analysis_data: AnalysisResponse
    report_id: str | None = None

@app.get("/health", tags=["Basic_Info"], status_code=200, description="健康检查接口")
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")

@app.get("/version", tags=["Basic_Info"], status_code=200, description="获取服务版本信息")
def get_version() -> VersionResponse:
    return VersionResponse(
        name=app.title,
        description=app.description,
        version=app.version
    )

@app.get("/analysis/config",
        status_code=200,
        tags=["Analysis_Config"],
        description="获取分析配置参数")
def get_analysis_config(
    analysis_config: Annotated[AnalysisConfigRequest, Query()]
) -> AnalysisConfigResponse:
    return AnalysisConfigResponse(chunk_size=analysis_config.chunk_size)

@app.post("/analysis/csv",
          status_code=200,
          tags=["Analysis"],  
          description="上传CSV文件进行分析") 
def analyze_csv_file(
    file:Annotated[UploadFile, File()],
    chunk_size:Annotated[int, Form(description="CSV分块大小", ge=1, le=10000)] = 500,
    export:Annotated[bool, Form(description="是否导出分析报告")] = False
) -> FormAnalysisResponse:
    MAX_UPLOAD_SIZE = 10 * 1024 * 1024
    if file.size is not None:
        if file.size == 0:
            raise HTTPException(
                status_code=400,
                detail="上传的文件为空，请上传包含表头和数据的 CSV 文件",
            )
        if file.size > MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=413,
                detail="上传的文件大小超过最大限制，请上传小于10MB的CSV文件",
            )
    if not file.filename or not file.filename.strip():
      raise HTTPException(
          status_code=400,
          detail="文件名不能为空"
      )

    if Path(file.filename).suffix.lower() != ".csv":
        raise HTTPException(
            status_code=415,
            detail="仅支持 CSV 文件"
        )
    try:
        with TemporaryDirectory() as temp_dir:
            temp_file_path = Path(temp_dir) /"input.csv"
            request = AnalysisRequest(
                input=str(temp_file_path),
                chunk_size=chunk_size,
            )
            actual_size = temp_file_path.stat().st_size
            if actual_size == 0:
              raise HTTPException(
                  status_code=422,
                  detail="上传文件为空"
              )

            if actual_size > MAX_UPLOAD_SIZE:
              raise HTTPException(
                  status_code=413,
                  detail="上传文件不能超过10 MiB"
              )
            with temp_file_path.open('wb') as target:
                shutil.copyfileobj(file.file, target)
            result = analyze_csv(request)
            if export:
                report_id = str(uuid4())
                response_dict = result.model_dump()
                output_path =  Path("reports") / f"{report_id}.json"
                write_json(response_dict, output_path)
                logger.info(f"分析报告已保存到 {output_path}")
                return FormAnalysisResponse(
                        file_name=file.filename,
                        chunk_size=chunk_size,
                        analysis_data=result,
                        report_id=report_id,
                    )
            logger.info(f"分析结果：{result}")

    except ValidationError as e: 
        logger.exception("csv数据校验异常") 
        raise HTTPException(
            status_code=500,
            detail="csv数据校验异常",
        ) from e
    
    except OSError as e:
        logger.exception("分析文件操作失败")
        raise HTTPException(
            status_code=500,
            detail="分析文件操作失败"
        ) from e
    
    except ValueError as e:
        logger.exception(e)
        raise HTTPException(
            status_code=500,
            detail="文件解析失败"
        ) from e
    
    return FormAnalysisResponse(
        file_name=file.filename,
        chunk_size=chunk_size,
        analysis_data=result,
    )
        
