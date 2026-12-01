'''
Description: 
Date: 2026-11-16 17:08:26
LastEditTime: 2026-11-23 20:37:16
'''
import argparse
from script.csvValidator import validate_csv_path
from script.analyser import analyszer_chunks
from script.jsonWriter import write_json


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

    if  args.chunk_size <=0:
      parser.error("分块大小chunk_size需大于0")

    print("文件路径：", args.input)
    print("分块大小：", args.chunk_size)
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
if __name__ == "__main__":
    main()