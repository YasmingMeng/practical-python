'''
Description: 
Date: 2026-11-21 23:59:19
LastEditTime: 2026-11-25 18:13:08
'''
import json
import pytest
from script.jsonWriter import write_json

@pytest.fixture
def simple_data():
    return {
        "total_rows": 20,
        "agent_counts": {"智能客服": 10, "知识库助手": 8, "客服助手": 2},
    }

def test_total_rows(simple_data):
    assert simple_data["total_rows"] == 20


def test_agent_counts(simple_data):
    assert simple_data["agent_counts"]["客服助手"] == 2

def test_write_json(tmp_path, simple_data):
    data = simple_data
    output_path = tmp_path / "reports" / "result.json"

    result = write_json(data, output_path)

    assert result.exists()
    assert result.is_absolute()

    with result.open("r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    assert loaded_data == data

#验证多级目录不存在时，函数能够自动创建目录并写入 JSON。
def test_write_json_nested_directory(tmp_path, simple_data):
    output_path = tmp_path/"a"/"b"/"c"/"result.json"
    data = simple_data
    result = write_json(data, output_path)
    assert result.is_file()
    assert result.is_absolute()
    with result.open("r", encoding="utf-8") as file:
            loaded_data = json.load(file)
    
    assert loaded_data == data

def test_write_json_overwrite(tmp_path):
    output_path = tmp_path / "result.json"
    data1 = {"total_rows": 10}
    data2 = {"total_rows": 20}

    write_json(data1, output_path)
    write_json(data2, output_path)

    with output_path.open("r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    assert loaded_data == data2

def test_write_json_exisit_path(tmp_path):
    output_path = tmp_path/"exist_dir"
    output_path.mkdir()

    with pytest.raises(IsADirectoryError):
        write_json({"total_rows": 10}, output_path)

def test_write_json_invalid(tmp_path):
    output_path = tmp_path / "invalid"/"setData.json"
    test_data =  set({
        1,"a","b","a",2
    })
    with pytest.raises(TypeError):
        write_json(test_data, output_path)