'''
Description: 
Date: 2026-12-20 00:51:47
LastEditTime: 2026-12-22 00:14:39
'''
from openai.types.chat import ChatCompletionMessageParam
from llm.factory import create_llm_client
from llm.registry import list_models


def main():

    print("输入exit退出，当前可用模型：")

    for model in list_models():
        print(f"{model.model_id}: {model.display_name}")

    model_id = input("请选择模型：").strip()

    client = create_llm_client(model_id)

    messages: list[ChatCompletionMessageParam] = [
        {
            "role": "system",
            "content": "你是一名专业的数据分析助手"
        }
    ]

    try:
        while True:

            question = input("User: ").strip()

            if question == "exit":
                break

            if not question:
                continue

            messages.append({
                "role": "user",
                "content": question
            })

            response = client.chat(messages)

            content = response.choices[0].message.content

            if content is None:
                print("模型未返回文本内容")
                break

            messages.append({
                "role": "assistant",
                "content": content
            })

            print(f"Assistant: {content}")

            if response.usage is not None:
                print(
                    f"Model: {response.model} | "
                    f"Tokens: {response.usage.total_tokens}"
                )

    finally:
        client.close()


if __name__ == "__main__":
    main()