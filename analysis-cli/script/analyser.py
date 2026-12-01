'''
Description: 分析器
Date: 2026-11-17 21:47:29
LastEditTime: 2026-11-27 19:52:09
'''
from .chunkReader import read_csv_in_chunks
from pathlib import Path
from .agentCounts import count_agents
from .day04 import count_missing_values
from .analysis_models import AnalysisResult, AgentCounts

#计算总行数
def analyze_rows(
    rows: list[dict[str, str | None]],
    headers: list[str]
) -> AnalysisResult:
    # TODO 1: 计算总行数
    # TODO 2: 调用 count_agents()
    # TODO 3: 调用 count_missing_values()
    # TODO 4: 组合结果并 return
    total_rows = len(rows)
    missing_counts = count_missing_values(rows, headers)
    agent_counts = count_agents(rows)
    analyze_value: AnalysisResult = {
        "total_rows": total_rows,
        "missing_counts": missing_counts,
        "agent_counts": agent_counts
    }
    # print("当前数据块的统计结果：", analyze_value)
    return analyze_value

def analyszer_chunks(
    file_path: str | Path,
    chunk_size: int,
) -> AnalysisResult:

    # TODO 1：复制 total，创建一个新字典 result
    # TODO 2：遍历 current 中的字段和数量
    # TODO 3：如果 result 已有字段，累加数量
    #         如果没有，则从 0 开始累加
    # TODO 4：返回 result
    total_rows = 0
    total_agent_counts: dict[str, int] = {}
    total_missing_counts: dict[str, int] = {}
    for rows, headers in read_csv_in_chunks(file_path, chunk_size):
      chunk_counts = analyze_rows(rows, headers)
      total_rows += chunk_counts["total_rows"]
      chunk_missing_counts = chunk_counts["missing_counts"]
      agent_counts = chunk_counts["agent_counts"]
      for field, count in chunk_missing_counts.items():
          total_missing_counts[field] = total_missing_counts.get(field, 0) + count 
      for agent, count in agent_counts.items():
          total_agent_counts[agent] = total_agent_counts.get(agent, 0) + count
    result: AnalysisResult = {
            "total_rows": total_rows,
            "missing_counts": total_missing_counts,
            "agent_counts":total_agent_counts
      }
    return result
