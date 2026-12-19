'''
Description: LLM客户端
Date: 2026-12-20 01:06:51
LastEditTime: 2026-12-20 03:43:22
'''
from openai.types.chat import (
    ChatCompletion,
    ChatCompletionMessageParam
)
from openai import OpenAI
from llm.config import LLMConfig


class LLMClient:

    def __init__(self, config: LLMConfig):
        self.config = config
        self.client = OpenAI(
            api_key=config.api_key.get_secret_value(),
            base_url=self.config.base_url,
            timeout=self.config.timeout
        )

    def chat(
        self,
        messages: list[ChatCompletionMessageParam],
        stream: bool = False
    ) -> ChatCompletion:
        return self.client.chat.completions.create(
            model=self.config.model,
            messages=messages,
            max_tokens=self.config.max_tokens,
            stream=stream,
            extra_body={
                "thinking": {"type": "disabled"}
            }
        )

    def close(self) -> None:
        self.client.close()
