'''
Description: 
Date: 2026-12-15 02:49:39
LastEditTime: 2026-12-18 01:14:32
'''
import pytest
from fastapi.testclient import TestClient 
from textwrap import dedent
from api import app

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client

@pytest.fixture(scope="module")
def file_content():
    file_content = dedent("""
        request_id,agent,status
        1,客服助手,success
        2,知识库助手,success
        3,客服助手,
        4,,failed
        5,路由助手,success
        """).strip()
    return file_content

def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"} 

def test_version(client: TestClient):
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {
         "name":"Data Analysis Service",
         "description":"AI 数据自动化分析服务",
         "version":"0.1.0"
    }

def test_analysis_config(client: TestClient):
    response = client.get("/analysis/config")
    assert response.status_code == 200
    assert response.json()["chunk_size"] == 500

def test_invalid_analysis_config(client: TestClient):
    response = client.get("/analysis/config?chunk_size=0")
    assert response.status_code == 422

def test_analyze_csv_success(client: TestClient, file_content: str):
    file = {
          "file": (
              "input.csv",
              file_content.encode("utf-8"),
              "text/csv"
          )
      }
    response = client.post("/analysis/csv", 
                           files=file,
                           data={"chunk_size": 2, "export": False})
    assert response.status_code == 200
    assert response.json() == {
        "file_name": "input.csv",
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

def test_analyze_without_export(client: TestClient, file_content: str  ):
    file = {
            "file": (
                "input.csv",
                file_content.encode("utf-8"),
                "text/csv"
            )
        }
    response = client.post("/analysis/csv", 
                           files=file,
                           data={"chunk_size": 500,})
    assert response.status_code == 200
    assert response.json()["report_id"] is None

def test_invalid_file_extension(client: TestClient, file_content: str):
    file = {
          "file": (
              "input.txt",
              file_content.encode("utf-8"),
              "text/plain"  
          )
      } 
    response = client.post("/analysis/csv", 
                           files=file,
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 415
    assert response.json()["detail"] == "仅支持 CSV 文件"

def test_empty_file(client: TestClient):
    file = {
          "file": (
              "input.csv",
              b"",
              "text/csv"
          )
      }
    response = client.post("/analysis/csv",
                           files=file,
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 400
    assert response.json()["detail"] == "上传的文件为空，请上传包含表头和数据的 CSV 文件"

def test_missing_file(client: TestClient):
    response = client.post("/analysis/csv",
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert any(error["msg"] == "Field required" and error["loc"] == ["body", "file"] for error in errors)

def test_file_too_large(client: TestClient):
    max_file_size = 10 * 1024 * 1024
    large_content = "a" * (max_file_size + 1)
    file = {
          "file": (
              "input.csv",
              large_content.encode("utf-8"),
              "text/csv"
          )
      }
    response = client.post("/analysis/csv",
                           files=file,
                           data={"chunk_size": 500, "export": False})
    assert response.status_code == 413
    assert response.json()["detail"] == "上传的文件大小超过最大限制，请上传小于10MB的CSV文件"

@pytest.mark.parametrize("chunk_size", [-1, 0, "abc", 100001])
def test_invalid_chunk_size(client: TestClient,file_content: str, chunk_size: int | str):
    file = {
          "file": (
              "input.csv",
              file_content.encode("utf-8"),
              "text/csv"
          )
      }  
    response = client.post("/analysis/csv",
                           files=file,
                           data={"chunk_size": chunk_size, "export": False})
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert any(error["loc"] == ["body", "chunk_size"] for error in errors)