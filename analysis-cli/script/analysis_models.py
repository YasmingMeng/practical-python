'''
Description: 
Date: 2026-11-27 18:16:55
LastEditTime: 2026-12-07 22:42:26
'''
import typing
from dataclasses import dataclass, field
from pydantic import BaseModel, field_validator, model_validator, Field
from typing import Self, Annotated

NonNegativeInt = Annotated[int, Field(ge=0)]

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
    
class AnalysisRequest(BaseModel):
    file_path: str
    chunk_size: int = Field(
        default=500, 
        description="CSV分块大小",
        gt=0,
        lt=10000)
    output_path:str
    @field_validator("file_path")
    @classmethod
    def validate_file_path(cls, value:str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("文件路径不能为空")
        return value

class AnalysisResponse(BaseModel):
    total_rows: NonNegativeInt 
    agent_counts: dict[str, NonNegativeInt]
    missing_counts: dict[str, NonNegativeInt]

    @model_validator(mode="after")
    def validate_agent_counts(self) -> Self:
        if sum(self.agent_counts.values()) > self.total_rows:
            raise ValueError("agent_counts的总和必须小于等于total_rows")
        return self
    
    @model_validator(mode="after")
    def validate_missing_counts(self) -> Self:
        if sum(self.missing_counts.values()) > self.total_rows:
            raise ValueError("missing_counts的总和必须小于等于total_rows")
        return self

    @model_validator(mode="after")
    def validate_total_rows(self) -> Self:
        if sum(self.agent_counts.values()) + sum(self.missing_counts.values()) > self.total_rows:
            raise ValueError("agent_counts和missing_counts的总和必须小于等于total_rows")
        return self