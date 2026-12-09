'''
Description: 
Date: 2026-11-16 17:08:26
LastEditTime: 2026-12-09 01:22:19
'''
import argparse
from script.csvValidator import validate_csv_path
from script.analyser import analyszer_chunks
from script.jsonWriter import write_json
from script.analysis_models import AnalysisRequest, AnalysisResponse
from pydantic import ValidationError


def main():
    
    parser = argparse.ArgumentParser(
      description="解析csv路径的工具"
    )

    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="需要解析的csv文件路径"
    )

    parser.add_argument(
      "--chunk-size",
      type=int,
      default=500,
      help="每个数据块的记录数量"
    )

    parser.add_argument(
      "--output",
      type=str,
      default=None,
      help="JSON 分析报告的输出路径"
      ) 
    args = parser.parse_args()
    try:
        request = AnalysisRequest(**vars(args))
        print("验证后的请求参数：", request)
    except ValidationError as e:
        parser.error(str(e))
    try:
      csv_path = validate_csv_path(request.input)
      print("验证后的文件路径：", csv_path)
      merged_data = analyszer_chunks(csv_path, request.chunk_size)
      try:
          analysis_response = AnalysisResponse.model_validate(merged_data)
      except ValidationError as e:
          parser.error(str(e))
      if request.output is not None:
          analysis_data = analysis_response.model_dump()
          analysis_json = write_json(analysis_data, request.output)
          print("分析报告已生成：", analysis_json)
      print("分析结果：", analysis_response)
    except FileNotFoundError:
        parser.error("文件不存在！！")
    except ValueError:
        parser.error("请上传csv文件！")
    except OSError:
        parser.error("无法创建输出目录！")
if __name__ == "__main__":
    main()