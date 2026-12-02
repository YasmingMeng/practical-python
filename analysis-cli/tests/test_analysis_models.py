'''
Description: 测试AnalysisReport模型
Date: 2026-12-02 00:13:37
LastEditTime: 2026-12-02 23:38:12
'''
import pytest
from dataclasses import asdict
from script.analysis_models import AnalysisReport

@pytest.fixture
def analysis_report() -> AnalysisReport:
    report = AnalysisReport(
        total_rows=5,
        agent_counts={
            "客服助手": 2,
            "知识库助手": 1,
            "路由助手": 1
        },
        missing_counts={
            "agent": 1,
            "status": 0
        }
    )
    return report

@pytest.fixture
def empty_analysis_report() -> AnalysisReport:
    return AnalysisReport()

def test_report_defaults(empty_analysis_report: AnalysisReport):
    assert empty_analysis_report.total_rows == 0
    assert empty_analysis_report.agent_counts == {}
    assert empty_analysis_report.missing_counts == {}


def test_report_independent_defaults():
    analysis_report_a = AnalysisReport()
    analysis_report_b = AnalysisReport()
    analysis_report_a.agent_counts["客服助手"] = 1
    analysis_report_a.missing_counts["agent"] = 1
    assert analysis_report_b.agent_counts == {}
    assert analysis_report_b.missing_counts == {}
    assert analysis_report_a.agent_counts["客服助手"] == 1

def test_report_total_agents(analysis_report: AnalysisReport):
    assert analysis_report.total_agents == 3

def test_report_total_missing_values(analysis_report: AnalysisReport):
    assert analysis_report.total_missing == 1

def test_report_total_agent_requests(analysis_report: AnalysisReport):
    assert analysis_report.total_agent_requests == 4

def test_report_serialization(analysis_report: AnalysisReport):
    assert asdict(analysis_report) == {
        "total_rows": 5,
        "agent_counts": {"客服助手": 2, "知识库助手": 1, "路由助手": 1},
        "missing_counts": {"agent": 1, "status": 0}
    }