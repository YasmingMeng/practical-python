'''
Description: 
Date: 2026-12-10 00:56:31
LastEditTime: 2026-12-12 03:45:12
'''
from fastapi import FastAPI, Query, UploadFile, File, Form, HTTPException
from typing import Annotated
from pydantic import BaseModel, Field, ValidationError
from tempfile import TemporaryDirectory
from pathlib import Path
import shutil
from script.analysis_models import AnalysisRequest
from service.analysis import analyze_csv
from script.analysis_models import AnalysisResponse
from script.jsonWriter import write_json

app = FastAPI(
    title="Data Analysis Service",
    description="AI 数据自动化分析服务",
    version="0.1.0"
)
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
    output: str | None = None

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
    file:Annotated[UploadFile, File()] = None,
    chunk_size:Annotated[int, Form(description="CSV分块大小", ge=1, le=10000)] = 500,
    output:Annotated[str, Form()] = None
) -> FormAnalysisResponse:
    if file is None:
        raise HTTPException(
            status_code=400,
            detail="请上传 CSV 文件",
        )

    if file.size == 0:
        raise HTTPException(
            status_code=400,
            detail="上传的文件为空，请上传包含表头和数据的 CSV 文件",
        )
    with TemporaryDirectory() as temp_dir:
        temp_file_path = Path(temp_dir) /file.filename
        request = AnalysisRequest(
            input=str(temp_file_path),
            chunk_size=chunk_size,
            output=output,
        )
        with temp_file_path.open('wb') as target:
            shutil.copyfileobj(file.file, target)
        try:
            result = analyze_csv(request)
            if request.output is not None:
                response_dict = result.model_dump()
                result_path = write_json(response_dict, request.output)
                print(f"分析报告已保存到 {result_path}")
            print("分析结果：", result)
        except ValidationError as e:  
            raise HTTPException(
                status_code=400,
                detail=str(e),
            )
        except OSError as e:
            raise HTTPException(
                status_code=500,
                detail=f"文件操作异常！{e}",
            )
        return FormAnalysisResponse(
            file_name=file.filename,
            chunk_size=chunk_size,
            analysis_data=result
        )
        
