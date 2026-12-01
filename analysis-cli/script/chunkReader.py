'''
Description: 
Date: 2026-11-19 19:52:39
LastEditTime: 2026-11-27 19:33:58
'''
import csv
from pathlib import Path
from collections.abc import Iterator

def read_csv_in_chunks(file_path: str | Path, chunk_size) -> Iterator[tuple[list[dict[str, str | None]], list[str]]]:
    # TODO 1: 打开 CSV 文件
    # TODO 2: 使用 csv.DictReader 读取
    # TODO 3: 获取 reader.fieldnames
    # TODO 4: 将读取结果转换为列表
    # TODO 5: 返回 (rows, headers)
    path = Path(file_path).expanduser()
    chunk: list[dict[str, str | None]] = []
    if not path.is_file():
        raise FileNotFoundError(f"CSV 文件不存在: {path}")
    if chunk_size <= 0:
        raise ValueError("chunk_size 必须大于 0")
    with path.open("r", encoding = "utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        headers = reader.fieldnames
        if headers is None:
            raise ValueError("csv文件表头为空，请校验后处理")
        headers = list(headers)
        for row in reader:
          chunk.append(row)
          if len(chunk) == chunk_size:
              print(f"处理数据块{len(chunk)}条")
              yield chunk, headers
              chunk = []
        if chunk:
            print(f"处理最后一块数据{len(chunk)}条")
            yield chunk, headers
