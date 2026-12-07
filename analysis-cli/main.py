'''
Description: 
Date: 2026-11-16 17:08:26
LastEditTime: 2026-12-07 23:52:34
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
        AnalysisRequest(**vars(args))
        
    except ValidationError as e:
        parser.error(str(e))

    # if  args.chunk_size <=0:
    #   parser.error("分块大小chunk_size需大于0")

    # print("文件路径：", args.input)
    # print("分块大小：", args.chunk_size)
    try:
      csv_path = validate_csv_path(args.input)
      print("验证后的文件路径：", csv_path)
      merged_data = analyszer_chunks(csv_path, args.chunk_size)
      if args.output is not None:
          output_path = write_json(merged_data, args.output)
          print("分析报告已生成：", output_path)
      print("分析结果：", merged_data)
    except FileNotFoundError:
        parser.error("文件不存在！！")
    except ValueError:
        parser.error("请上传csv文件！")
    except OSError:
        parser.error("无法创建输出目录！")
    try:
        analysis_response = AnalysisResponse.model_validate(**merged_data)
        print("分析响应：", analysis_response)
    except ValidationError as e:
        parser.error(str(e))
    analysis_data = merged_data.model_dump()
    analysis_json = write_json(analysis_data, args.output)
    print("分析报告已生成：", analysis_json)
if __name__ == "__main__":
    main()