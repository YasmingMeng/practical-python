'''
Description: 
Date: 2026-11-25 18:33:15
LastEditTime: 2026-11-25 22:27:27
'''
import pytest
import csv
import script.analyser as analyser

@pytest.fixture
def sample_csv(tmp_path):
    file_path = tmp_path / "simple_data.csv"

    headers = ["request_id", "agent", "status"]

    rows = [
        {"request_id": "1", "agent": "客服助手", "status": "success"},
        {"request_id": "2", "agent": "知识库助手", "status": "success"},
        {"request_id": "3", "agent": "客服助手", "status": ""},
        {"request_id": "4", "agent": "", "status": "failed"},
        {"request_id": "5", "agent": "路由助手", "status": "success"},
    ]

    with file_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    return file_path

@pytest.fixture(params=[1, 2, 3, 5, 10])
def chunk_size(request):
    return request.param

@pytest.fixture
def analysis_result(sample_csv, chunk_size):
    return analyser.analyszer_chunks(sample_csv, chunk_size=chunk_size)

# @pytest.mark.parametrize("chunk_size",[1,2,3,5,10])
def test_csv_total_rows(analysis_result):
    assert analysis_result["total_rows"] == 5

# @pytest.mark.parametrize("chunk_size",[1,2,3,5,10])
def test_csv_agent_counts(analysis_result):
    assert analysis_result["agent_counts"] == {
        "客服助手": 2,
        "知识库助手": 1,
        "路由助手": 1
    }
    
# @pytest.mark.parametrize("chunk_size",[1,2,3,5,10])
def test_csv_missing_counts(analysis_result):
    assert analysis_result["missing_counts"]["agent"] == 1
    assert analysis_result["missing_counts"]["status"] == 1
