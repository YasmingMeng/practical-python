'''
Description: 
Date: 2026-11-16 17:08:26
LastEditTime: 2026-12-10 00:35:00
'''
import argparse
from script.analysis_models import AnalysisRequest
from pydantic import ValidationError
from script.jsonWriter import write_json
from service.analysis import analyze_csv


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
      response = analyze_csv(request)
      if request.output is not None:
          response_dict = response.model_dump()
          result_path = write_json(response_dict, request.output)
          print(f"分析报告已保存到 {result_path}")
      print("分析结果：", response)
    except ValidationError as e:  
        parser.error(str(e))
    except FileNotFoundError:
        parser.error("文件不存在！！")
    except ValueError:
        parser.error("请上传csv文件！")
    except OSError as e:
        parser.error(f"文件操作异常！{e}")
if __name__ == "__main__":
    main()