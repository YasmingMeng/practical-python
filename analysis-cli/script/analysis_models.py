'''
Description: 
Date: 2026-11-27 18:16:55
LastEditTime: 2026-11-27 18:56:50
'''
import typing

class AgentCounts(typing.TypedDict):
    agent: str
    count: int

class AnalysisResult(typing.TypedDict):
    total_rows:int
    missing_counts: dict[str, int]
    agent_counts: dict[str, int]