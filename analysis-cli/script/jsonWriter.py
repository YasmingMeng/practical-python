'''
Description: 
Date: 2026-11-22 00:00:54
LastEditTime: 2026-11-24 20:54:33
'''
import json
from pathlib import Path

def write_json(
    data: dict,
    output_path: str | Path
) -> Path:
    
   # TODO 1：将 output_path 转换为 Path

    # TODO 2：获取输出文件的父目录

    # TODO 3：如果父目录不存在，自动创建

    # TODO 4：使用 with open() 或 Path.open()
    #          将 data 写入 JSON 文件

    # TODO 5：返回输出文件的绝对路径
    try:
        output_path = Path(output_path)
        parent_dir = output_path.parent
        parent_dir.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)  
        return output_path.absolute()
    except OSError as e:
        raise 
if __name__ == "__main__":
    test_data = {
        "total_rows": 20,
        "agent_counts": {
            "智能客服": 12,
            "知识库助手": 8
        },
        "missing_counts": {
            "request_id": 2
        }
    }
    
    loaded_path = write_json(
    test_data,
    "reports/test_output/nested/result.json"
    )

    assert loaded_path.exists()
    assert loaded_path.is_file()
    assert loaded_path.is_absolute()

    print("JSON Writer 全部测试通过")
    with loaded_path.open("r", encoding="utf-8") as file:    
            loaded_data = json.load(file)
    assert loaded_data == test_data
    
