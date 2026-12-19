'''
Description: LLM配置
Date: 2026-12-20 01:06:41
LastEditTime: 2026-12-20 03:23:12
'''
from pydantic import BaseModel, SecretStr
import os
from dotenv import load_dotenv

load_dotenv()

#LLM配置
class LLMConfig(BaseModel):
    api_key: SecretStr
    base_url: str
    model: str
    timeout: float
    max_tokens: int
    max_retries: int = 2

config = LLMConfig(api_key=SecretStr(os.environ["DEEPSEEK_API_KEY"]),
                   base_url=os.environ["LLM_BASE_URL"],
                   model="deepseek-flash",
                   timeout=60.0,
                   max_tokens=500)  

def load_llm_config() -> LLMConfig:
    return config