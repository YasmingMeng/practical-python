'''
Description: LLM配置
Date: 2026-12-20 01:06:41
LastEditTime: 2026-12-21 23:55:18
'''
from pydantic import BaseModel, SecretStr, Field, ConfigDict
import os
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

class ProviderDefinition(TypedDict):
    api_key_env: str
    base_url: str
    timeout: float
    max_retries: int

class ProviderConfig(BaseModel):
    model_config = ConfigDict(frozen=True)

    provider_id: str
    api_key: SecretStr
    base_url: str = Field(description="LLM模型基础URL")
    timeout: float = Field(description="请求超时时间", ge=0.0, le=60.0)
    max_retries: int = Field(description="最大重试次数", ge=0, le=5)
    
class ModelConfig(BaseModel):
    model_config = ConfigDict(frozen=True)
    
    model_id: str = Field(min_length=1, description="LLM模型ID")
    provider_id: str = Field(min_length=1, description="LLM模型提供者ID")
    model: str = Field(min_length=1, description="LLM模型名称")
    display_name: str = Field(min_length=1, description="LLM模型显示名称")
    max_tokens: int = Field(description="最大生成token数", ge=1, le=4096) 
    
class ChatOptions(BaseModel):
    temperature: float | None = Field(description="温度参数", ge=0, le=1, default=None)
    max_tokens: int | None = Field(description="最大生成token数", ge=1, le=4096, default=None)
    stream: bool = Field(description="是否流式输出", default=False)

#LLM配置
class LLMConfig(BaseModel):
    model_config = ConfigDict(frozen=True)
    
    api_key: SecretStr
    base_url: str = Field(description="LLM模型基础URL")
    model: str = Field(min_length=1, description="LLM模型名称")
    timeout: float = Field(description="请求超时时间", ge=0.0, le=60.0)
    max_tokens: int = Field(description="最大生成token数", ge=1, le=1024)
    max_retries: int = Field(description="最大重试次数", ge=0, le=5, default=2)

    
config = LLMConfig(api_key=SecretStr(os.environ["DEEPSEEK_API_KEY"]),
                   base_url=os.environ["LLM_BASE_URL"],
                   model="deepseek-flash",
                   timeout=60.0,
                   max_tokens=500)  

def load_llm_config() -> LLMConfig:
    return config
