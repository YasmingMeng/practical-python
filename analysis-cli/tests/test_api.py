'''
Description: 
Date: 2026-12-15 02:49:39
LastEditTime: 2026-12-17 00:09:54
'''
import pytest
from fastapi.testclient import TestClient 
from api import app

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client

@pytest.fixture(scope="module")
def csv_file():
    csv_content = """
        request_id,agent,status
        1,客服助手,success
        2,知识库助手,success
        3,客服助手,
        4,,failed
        5,路由助手,success
        """
    file = {
        "file": (
            "input.csv",
            csv_content.encode("utf-8"),
            "text/csv"
        )
    }
    return file

@pytest.fixture(scope="module")
def txt_file():
    txt_content = """
        request_id,agent,status
        1,客服助手,success
        2,知识库助手,success
        3,客服助手,
        4,,failed
        5,路由助手,success
        """
    file = {
        "file": (
            "input.txt",
            txt_content.encode("utf-8"),
            "text/plain"  
        )
    }
    return file

@pytest.fixture(scope="module")
def empty_file():
    file = {
        "file": (
            "input.txt",
            b"",
            "text/plain"  
        )
    }
    return file

def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"} 

def test_version(client: TestClient):
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": "0.1.0"}

def test_analysis_config(client: TestClient):
    response = client.get("/analysis/config")
    assert response.status_code == 200
    assert response.json()["chunk_size"] == 500

def test_invalid_analysis_config(client: TestClient):
    response = client.get("/analysis/config",
                          files=csv_file,
                          data={"chunk_size": 0})
    assert response.status_code == 400
    assert response.json()["detail"] == "chunk_size must be between 1 and 10000"

def test_analyze_csv_success():
    response = client.post("/analysis/csv", 
                           files=csv_file,
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 200
    assert response.json() == {
        "file_name": "sample.csv",
        "chunk_size": 2,
        "analysis_data": {
            "total_rows": 5,
            "agent_counts": {
                "客服助手": 2,
                "知识库助手": 1,
                "路由助手": 1
            },
            "missing_counts": {
                "request_id": 0,
                "agent": 1,
                "status": 1
            } 
        },
        "report_id": None
    }

def test_analyze_without_export():
    response = client.post("/analysis/csv", 
                           files=csv_file,
                           data={"chunk_size": 500,})
    assert response.status_code == 200
    assert response.json()["report_id"] is None

def test_invalid_file_extension():
    response = client.post("/analysis/csv", 
                           files=txt_file,
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 415
    assert response.json()["detail"] == "仅支持 CSV 文件"

def test_empty_file():
    response = client.post("/analysis/csv",
                           files=empty_file,
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 400
    assert response.json()["detail"] == "上传文件为空"

def test_missing_file():
    response = client.post("analysis/csv",
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 422
    assert response.json()["detail"] == "文件不能为空"
