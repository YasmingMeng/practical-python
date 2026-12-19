'''
Description: 
Date: 2026-12-20 00:51:47
LastEditTime: 2026-12-20 03:42:44
'''
from llm.config import load_llm_config
from llm.llm_client import LLMClient
from openai.types.chat import ChatCompletionMessageParam

def main():
    LLM_config = load_llm_config()
    client = LLMClient(LLM_config)
    messages: list[ChatCompletionMessageParam] = [
        {
            "role": "system",
            "content": "你是一名专业的架构师"
        },
        {
            "role": "user",
            "content": "我正在开发一个 CSV 数据分析 Agent，项目名称是 DataPilot。"
        }
    ]
    response = client.chat(messages=messages)
    messages.append({
        "role": "assistant",
        "content": response.choices[0].message.content
    })
    print(f"Messages Round 1: {messages}")

    messages.append({"role": "user", "content": "我的项目叫什么名字？"})
    response = client.chat(messages=messages)
    messages.append({
        "role": "assistant",
        "content": response.choices[0].message.content
    })
    print(f"Messages Round 2: {messages}")

if __name__ == "__main__":
    main()