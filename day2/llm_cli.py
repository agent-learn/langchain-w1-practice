#!/usr/bin/env python3
"""
🤖 LLM CLI Tool - 在终端直接和大语言模型对话

使用方法：
    python llm_cli.py -p "你好"
    python llm_cli.py -f prompt.txt --system "你是老师" --stream
    python llm_cli.py -p "写首诗" -o poem.txt --temperature 0.8
"""

import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sys
import json
import time
import argparse
from pathlib import Path
from functools import wraps
from typing import Optional,Generator

import requests
from dotenv import load_dotenv
from colorama import init,Fore,Back,Style

init(autoreset=True)
#dotenv_path = Path("/home/agent/dev/agent-learn/.env")
#load_dotenv(dotenv_path=dotenv_path)
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))

API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not API_KEY:
    print(f"{Fore.RED}❌ 错误: 未找到 DEEPSEEK_API_KEY{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}💡 请在 .env 文件中设置: DEEPSEEK_API_KEY=your-key-here{Style.RESET_ALL}")
    sys.exit(1)

API_URL = "https://api.deepseek.com/v1/chat/completions"
DEFAULT_MODEL = "deepseek-chat"

def retry(max_attempts: int=3,base_delay: float=1.0):

    def decorator(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            last_exception=None
            for attempt in range(1,max_attempts+1):
                try:
                    return func(*args,**kwargs)
                except (requests.ConnectionError,requests.Timeout) as e:
                    last_exception=e
                    if attempt < max_attempts:
                        delay=base_delay * (2 ** (attempt-1))
                        print(f"{Fore.YELLOW}⚠️ 第 {attempt} 次尝试失败，{delay:.1f}秒后重试...{Style.RESET_ALL}")
                        time.sleep(delay)
                    else:
                        print(f"{Fore.RED}❌ 重试 {max_attempts} 次后仍然失败{Style.RESET_ALL}")
            raise last_exception
        return wrapper
    return decorator

@retry(max_attempts=3)
def call_llm(
    messages: list,
    model: str = DEFAULT_MODEL,
    temperature: float=0.7,
    stream: bool=False
) -> Generator[str,None,None]:
    """
    调用 LLM API
    """
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload={
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "stream": stream
    }

    response=requests.post(
        API_URL,
        headers=headers,
        json=payload,
        stream=stream,
        timeout=60
    )

    if response.status_code !=200:
        error_msg=f"API 错误 ({response.status_code}): {response.text}"
        print(f"{Fore.RED}❌ {error_msg}{Style.RESET_ALL}")
        raise Exception(error_msg)

    if stream:
        full_response=""
        for line in response.iter_lines():
            if line:
                line=line.decode("utf-8")
                if line.startswith("data: "):
                    data=line[6:]
                    if data == "[DONE]":
                        break
                    try:
                        chunk=json.loads(data)
                        content=chunk["choices"][0]["delta"].get("content","")
                        if content:
                            full_response += content
                            yield content
                    except json.JSONDecodeError:
                        continue

    else:
        data=response.json()
        content=data["choices"][0]["message"]["content"]
        yield content

def main():
    parser=argparse.ArgumentParser(
        description="🤖 LLM CLI Tool - 在终端直接和大语言模型对话",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  %(prog)s -p "你好，介绍一下自己"
  %(prog)s -f prompt.txt --system "你是一个诗人" -o poem.md
  %(prog)s -p "讲个笑话" --stream
        """
    )

    input_group=parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("-p", "--prompt", help="直接输入提示词")
    input_group.add_argument("-f", "--file", type=str, help="从文件读取提示词")

    parser.add_argument("--system", type=str, default="", help="系统提示词")
    parser.add_argument("-o", "--output", type=str, help="输出到文件")
    parser.add_argument("--stream", action="store_true", help="启用流式输出")
    parser.add_argument("--model", type=str, default=DEFAULT_MODEL, help=f"模型名称 (默认: {DEFAULT_MODEL})")
    parser.add_argument("--temperature", type=float, default=0.7, help="温度参数 0-2 (默认: 0.7)")

    args=parser.parse_args()

    if args.prompt:
        prompt=args.prompt
    else:
        file_path=Path(args.file)
        if not file_path.exists():
            print(f"{Fore.RED}❌ 文件不存在: {args.file}{Style.RESET_ALL}")
            sys.exit(1)
        prompt=file_path.read_text(encoding="utf-8")

    messages=[]
    if args.system:
        messages.append({"role":"system","content":args.system})
    messages.append({"role":"user","content":prompt})

    print(f"\n{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"🚀 发送请求")
    print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}")
    print(f"  Model: {args.model}")
    print(f"  Temperature: {args.temperature}")
    print(f"  Stream: {'✅ 开启' if args.stream else '❌ 关闭'}")
    if args.system:
        print(f"  System: {args.system[:50]}...")
    print(f"  Prompt: {prompt[:80]}..." if len(prompt) > 80 else f"  Prompt: {prompt}")

    try:
        print(f"\n{Fore.GREEN}📝 回复:{Style.RESET_ALL}\n")
        full_response=""
        for chunk in call_llm(
            messages=messages,
            model=args.model,
            temperature=args.temperature,
            stream=args.stream
        ):
            if args.stream:
                print(chunk,end="",flush=True)
            full_response += chunk

        if not args.stream:
            print(full_response)

        if args.output:
            output_path=Path(args.output)
            output_path.write_text(full_response,encoding="utf-8")
            print(f"\n\n{Fore.GREEN}📄 已保存到: {output_path.resolve()}{Style.RESET_ALL}")

        print(f"\n\n{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"📊 统计")
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}")
        print(f"  输入长度: {len(prompt)} 字符")
        print(f"  输出长度: {len(full_response)} 字符")
        print(f"  消耗 Token: ~{len(full_response) * 4 // 3} (估算)")

    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}⚠️ 用户中断{Style.RESET_ALL}")
        sys.exit(0)

    except Exception as e:
        print(f"\n{Fore.RED}❌ 错误: {e}{Style.RESET_ALL}")
        sys.exit(1)


# ====== 程序入口 ======
if __name__ == "__main__":
    main()