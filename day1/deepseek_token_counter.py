from dotenv import load_dotenv
import os
from pathlib import Path

from openai import OpenAI

#dotenv_path = Path("/home/agent/dev/agent-learn/.env")
#load_dotenv(dotenv_path=dotenv_path)
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))

""" client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

def chat_with_token_stats(messages):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=False
    )

    usage=response.usage

    print("📊 Token 使用报告")
    print("-" * 40)
    print(f"输入 Tokens (Prompt):    {usage.prompt_tokens:,}")
    print(f"输出 Tokens (Completion): {usage.completion_tokens:,}")
    print(f"总计 Tokens:             {usage.total_tokens:,}")

    prompt_cost=usage.prompt_tokens * 0.5 / 1_000_000
    completion_cost=usage.completion_tokens * 2.0 / 1_000_000
    total_cost=prompt_cost + completion_cost

    print(f"\n💰 费用估算")
    print(f"输入费用: ¥{prompt_cost:.6f}")
    print(f"输出费用: ¥{completion_cost:.6f}")
    print(f"总计费用: ¥{total_cost:.6f}")

    return response.choices[0].message.content

messages=[
    {"role":"user","content":"用 Python 实现一个快速排序算法"}
]

result=chat_with_token_stats(messages)
print(f"\n📝 回复内容:\n{result[:200]}...") """

""" class ConversationManager:
    def __init__(self,api_key: str):
        self.client=OpenAI(api_key=api_key,base_url="https://api.deepseek.com")
        self.messages=[]
        self.total_prompt_tokens=0
        self.total_completion_tokens=0

    def add_system_message(self,content: str):
        self.messages.append({"role":"system","content":content})

    def chat(self,user_message: str) -> str:
        self.messages.append({"role":"user","content":user_message})

        response=self.client.chat.completions.create(
            model="deepseek-chat",
            messages=self.messages,
            stream=False
        )

        usage=response.usage
        self.total_prompt_tokens +=usage.prompt_tokens
        self.total_completion_tokens +=usage.completion_tokens

        assistant_message=response.choices[0].message.content

        self.messages.append({"role":"assistant","content":assistant_message})

        return assistant_message

    def print_summary(self):
        total=self.total_prompt_tokens + self.total_completion_tokens
        total_cost=(
            self.total_prompt_tokens * 0.5 / 1_000_000 +
            self.total_completion_tokens * 2.0 / 1_000_000
        )

        print("\n" + "="*50)
        print("📊 会话累计统计")
        print(f"消息轮次: {len(self.messages) // 2}")
        print(f"累计输入 Tokens: {self.total_prompt_tokens:,}")
        print(f"累计输出 Tokens: {self.total_completion_tokens:,}")
        print(f"累计总计 Tokens: {total:,}")
        print(f"累计估算费用: ¥{total_cost:.6f}")
        print("="*50)

if __name__ == "__main__":
    manager=ConversationManager(api_key=os.getenv("DEEPSEEK_API_KEY"))
    manager.add_system_message("你是一个 Python 专家")

    print("👤 用户: 什么是装饰器？")
    reply1=manager.chat("什么是装饰器？")
    print(f"🤖 DeepSeek: {reply1[:100]}...\n")

    print("👤 用户: 给个例子")
    reply2=manager.chat("给个例子")
    print(f"🤖 DeepSeek: {reply2[:100]}...\n")

    print("👤 用户: 解释闭包")
    reply3=manager.chat("解释闭包")
    print(f"🤖 DeepSeek: {reply3[:100]}...\n")

    manager.print_summary() """


""" client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
def stream_with_token_count(messages):
    response=client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=True
    )

    full_content=""
    final_usage=None

    for chunk in response:
        if hasattr(chunk,'usage') and chunk.usage:
            final_usage=chunk.usage

        if chunk.choices[0].delta.content:
            content=chunk.choices[0].delta.content
            full_content +=content
            print(content,end='',flush=True)

    print("\n\n" + "="*40)
    if final_usage:
        print(f"输入 Tokens: {final_usage.prompt_tokens:,}")
        print(f"输出 Tokens: {final_usage.completion_tokens:,}")
        print(f"总计 Tokens: {final_usage.total_tokens:,}")
    else:
        print("⚠️ 未能获取 Token 统计信息")

    return full_content

if __name__ == "__main__":
    messages = [
        {"role": "system", "content": "你是一个知识渊博的助手"},
        {"role": "user", "content": "用 Python 实现一个二分查找算法"}
    ]
    
    result = stream_with_token_count(messages) """


import matplotlib.pyplot as plt
from collections import Counter

def analyze_token_distribution(text: str):
    chinese_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    english_words = len([2 for w in text.split() if w.isascii()])

    estimated_tokens=chinese_chars *1.5 + english_words *1.3

    print(f"📊 Token 分布分析")
    print(f"中文字符数: {chinese_chars}")
    print(f"英文单词数: {english_words}")
    print(f"估算 Token 数: {estimated_tokens:.0f}")
    print(f"实际 Token 数: （需调用 API 获取）")

    char_freq=Counter(c for c in text if c.isalpha())
    top_chars=char_freq.most_common(10)

    print(f"\n🔤 最常见字符: {top_chars}")

sample_text="量子纠缠是量子力学中最神秘的现象之一..."
analyze_token_distribution(sample_text)