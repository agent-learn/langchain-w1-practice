""" from dotenv import load_dotenv
import os
from pathlib import Path

from openai import OpenAI

dotenv_path = Path("/home/agent/dev/agent-learn/.env")
load_dotenv(dotenv_path=dotenv_path)

#load_dotenv(dotenv_path="../.env")


client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

def stream_chat():
    messages = [
        {"role":"system","content":"你是一个知识渊博的助手"},
        {"role":"user","content":"请用200字解释什么是量子纠缠"}
    ]

    print("🤖 DeepSeek 回复：\n")

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=True
    )

    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            full_response += content
            print(content,end='',flush=True)

    print("\n\n✅ 完整回复已接收")
    return full_response

if __name__ == "__main__":
    result = stream_chat() """

from dotenv import load_dotenv
import os
from pathlib import Path

#dotenv_path = Path("/home/agent/dev/agent-learn/.env")
#load_dotenv(dotenv_path=dotenv_path)
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))

import time
from openai import OpenAI

class DeepSeekStreamClient:
    def __init__(self,api_key:str):
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com"
        )

    def stream_with_retry(self,messages,max_retries=3):
        for attempt in range(max_retries):
            try:
                return self._do_stream(messages)
            except Exception as e:
                print(f"\n! 第 {attempt+1} 次尝试失败: {e}")
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    print(f"⏳ 等待 {wait_time} 秒后重试...")
                    time.sleep(wait_time)
                else:
                    raise

    def _do_stream(self,messages):
        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            stream=True,
            temperature=0.7,
            max_tokens=1024,
        ) 

        collected_messages = []
        for chunk in response:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                collected_messages.append(content)
                print(content,end='',flush=True)

        return ''.join(collected_messages)

if __name__ == "__main__":
    client = DeepSeekStreamClient(api_key=os.getenv("DEEPSEEK_API_KEY"))

    messages = [
        {"role":"system","content":"你是一个编程导师"},
        {"role":"user","content":"请用 Python 实现一个二分查找算法"}
    ] 

    print("🎯 正在请求 DeepSeek...\n")
    response = client.stream_with_retry(messages)
    print(f"\n\n📊 共生成 {len(response)} 个字符")         