'''
Description: 
Date: 2026-11-20 17:09:08
LastEditTime: 2026-11-20 21:01:52
'''
from pathlib import Path
BASE_DIR =  Path(__file__).resolve().parent.parent

def validate_csv_path(file_path: str) -> Path:
    # TODO：校验文件路径
    
    path = Path(file_path).expanduser()
    if path.is_dir():
      raise ValueError("不支持目录解析！")
    if not path.exists():
        raise FileNotFoundError("文件不存在！！")
    if not path.is_file() or path.suffix.lower() != ".csv":
        raise ValueError("请上传csv文件！")
    return path.resolve()
if __name__ == "__script__":
    assert validate_csv_path("data/logs1.csv").is_file()

    try:
        validate_csv_path("data/not-exist.csv")
    except FileNotFoundError:
        print("不存在文件测试通过")

    try:
        validate_csv_path("data/")
    except ValueError:
        print("目录校验测试通过")

    try:
        validate_csv_path("data/test.txt")
    except ValueError:
        print("文件类型错误校验通过")
    else:
        raise AssertionError("预期抛出 ValueError，但没有抛出")

    result = validate_csv_path("data/logs1.csv")

    assert isinstance(result, Path)
    assert result.is_absolute()

    print("绝对路径返回测试通过")