'''
Description: 
Date: 2026-12-20 04:00:00
LastEditTime: 2026-12-22 00:09:51
'''
from llm.config import LLMConfig
from llm.registry import get_provider_config, get_model_config
from llm.llm_client import LLMClient
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

def create_llm_client(model_id: str) -> LLMClient:
    try:
      print(model_id, "config==========================")
      model_config = get_model_config(model_id)
      print(model_config, "model_config==========================")
      provider_config = get_provider_config(model_config.provider_id)
      print(provider_config, "provider_config==========================")
      config = LLMConfig(
            api_key=provider_config.api_key,
            base_url=provider_config.base_url,
            model = model_config.model,
            max_tokens=model_config.max_tokens,
            timeout=provider_config.timeout,
            max_retries=provider_config.max_retries
        )
    except ValueError as e:
        logger.info(f"创建 LLM 配置失败，服务厂商为 {model_config.provider_id}，模型为 {model_id}，错误信息为 {e}")
        raise ValueError(f"创建 LLM 配置失败，模型为 {model_id}")
    except Exception as e:
        logger.info(f"创建 LLM 配置失败，服务厂商为 {model_config.provider_id}，模型为 {model_id}，错误信息为 {e}")
        raise ValueError(f"创建 LLM 配置失败，模型为 {model_id}")
    return LLMClient(config)
