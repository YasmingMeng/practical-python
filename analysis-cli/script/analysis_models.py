'''
Description: 
Date: 2026-11-27 18:16:55
LastEditTime: 2026-12-02 23:37:31
'''
import typing
from dataclasses import dataclass, field, asdict

class AgentCounts(typing.TypedDict):
    agent: str
    count: int

class AnalysisResult(typing.TypedDict):
    total_rows:int
    missing_counts: dict[str, int]
    agent_counts: dict[str, int]

@dataclass
class AnalysisReport:
    total_rows: int = 0
    agent_counts: dict[str, int] = field(default_factory=dict)
    missing_counts: dict[str, int] = field(default_factory=dict)

    @property
    def total_agents(self) -> int:
        return len(self.agent_counts)

    @property
    def total_missing(self) -> int:
        return sum(self.missing_counts.values())

    @property
    def total_agent_requests(self) -> int:
        return sum(self.agent_counts.values())
    
