'''
Description: 
Date: 2026-12-20 03:59:37
LastEditTime: 2026-12-22 00:12:54
'''
from llm.config import ProviderDefinition, ModelConfig, ProviderConfig
from pydantic import SecretStr
import os
from dotenv import load_dotenv

PROVIDER_REGISTRY: dict[str, ProviderDefinition] = {
    "deepseek": {
        "api_key_env": "DEEPSEEK_API_KEY",
        "base_url": "https://api.deepseek.com",
        "timeout": 60.0,
        "max_retries": 2
    }
}

MODEL_REGISTRY: dict[str, ModelConfig] = {
   "deepseek-fast": ModelConfig(
        model_id="deepseek-fast",
        provider_id="deepseek",
        model="deepseek-flash",
        display_name="DeepSeek Fast",
        max_tokens=1024
    ),
    "deepseek-pro": ModelConfig(
        model_id="deepseek-pro",
        provider_id="deepseek",
        model="deepseek-v4-pro",
        display_name="DeepSeek Pro",
        max_tokens=4096
    )
}

def get_provider_config(provider_id: str) -> ProviderConfig:
    provider_config = PROVIDER_REGISTRY.get(provider_id)
    if provider_config is None: 
        raise ValueError(f"不支持的服务厂商，ID为 {provider_id}")
    load_dotenv()
    api_key = os.getenv(provider_config["api_key_env"])
    if api_key is None:
        raise ValueError(f"未设置环境变量 {provider_config['api_key_env']}")
    provider_config["api_key"] = SecretStr(api_key)
    return ProviderConfig( 
        provider_id=provider_id,
        **provider_config)

def get_model_config(model_id: str) -> ModelConfig:
    model_config = MODEL_REGISTRY.get(model_id)
    if model_config is None:
        raise ValueError(f"不支持的模型ID，ID为 {model_id}")
    return model_config

def list_models() -> list[ModelConfig]:
    return list(MODEL_REGISTRY.values())