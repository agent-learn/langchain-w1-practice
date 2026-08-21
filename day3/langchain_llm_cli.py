#!/usr/bin/env python3
"""
🤖 LLM CLI Tool - LangChain 版
在终端直接和大语言模型对话

使用方法：
    python llm_cli_langchain.py -p "你好"
    python llm_cli_langchain.py -f prompt.txt --system "你是老师" --stream
    python llm_cli_langchain.py -p "写首诗" -o poem.txt --temperature 0.8
"""

import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sys
import argparse
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from colorama import init, Fore, Style
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.callbacks.streaming_stdout import StreamingStdOutCallbackHandler

init(autoreset=True)

#dotenv_path = Path("/home/agent/dev/agent-learn/.env")
#load_dotenv(dotenv_path=dotenv_path)
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))

API_KEY=os.getenv("DEEPSEEK_API_KEY")
if not API_KEY:
    print(f"{Fore.RED}❌ 错误: 未找到 DEEPSEEK_API_KEY{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}💡 请在 .env 文件中设置: DEEPSEEK_API_KEY=your-key-here{Style.RESET_ALL}")
    sys.exit(1)

DEFAULT_MODEL="deepseek-chat"

def create_llm(model: str = DEFAULT_MODEL,temperature: float = 0.7,stream: bool = False) -> ChatOpenAI:
    """
    创建 LangChain LLM 实例
    """
    callbacks=[StreamingStdOutCallbackHandler()] if stream else None

    llm=ChatOpenAI(
        model=model,
        api_key=API_KEY,
        base_url="https://api.deepseek.com/v1",
        temperature=temperature,
        streaming=stream,
        callbacks=callbacks,
        max_retries=3,
        request_timeout=60
    )
    return llm

def build_messages(prompt: str,system_prompt: Optional[str]=None) -> list:
    """
    构建消息列表
    """
    messages=[]
    if system_prompt:
        messages.append(SystemMessage(content=system_prompt))
    messages.append(HumanMessage(content=prompt))
    return messages

def main():
    parser=argparse.ArgumentParser(
        description="🤖 LLM CLI Tool - LangChain 版",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  %(prog)s -p "你好，介绍一下自己"
  %(prog)s -f prompt.txt --system "你是一个诗人" -o poem.md
  %(prog)s -p "讲个笑话" --stream
        """
    )

    input_group=parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("-p","--prompt",help="直接输入提示词")
    input_group.add_argument("-f","--file",type=str,help="从文件读取提示词")

    parser.add_argument("--system",type=str,default="",help="系统提示词")
    parser.add_argument("-o","--output",type=str,help="输出到文件")
    parser.add_argument("--stream",action="store_true",help="启用流式输出")
    parser.add_argument("--model",type=str,default=DEFAULT_MODEL,help=f"模型名称 (默认: {DEFAULT_MODEL})")
    parser.add_argument("--temperature",type=float,default=0.7,help="温度参数 0-2 (默认: 0.7)")

    args=parser.parse_args()

    if args.prompt:
        prompt=args.prompt
    else:
        file_path=Path(args.file)
        if not file_path.exists():
            print(f"{Fore.RED}❌ 文件不存在: {args.file}{Style.RESET_ALL}")
            sys.exit(1)
        prompt=file_path.read_text(encoding="utf-8")

    messages=build_messages(prompt,args.system if args.system else None)

    llm=create_llm(
        model=args.model,
        temperature=args.temperature,
        stream=args.stream
    )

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

        if not args.stream:
            response=llm.invoke(messages)
            print(response.content)
            full_response=response.content
        else:
            full_response=""
            for chunk in llm.stream(messages):
                if chunk.content:
                    full_response += chunk.content

        if args.output:
            output_path=Path(args.outpout)
            output_path.write_text(full_response,encoding="utf-8")
            print(f"\n\n{Fore.GREEN}📄 已保存到: {output_path.resolve()}{Style.RESET_ALL}")

        print(f"\n\n{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"📊 统计")
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}")
        print(f"  输入长度: {len(prompt)} 字符")
        print(f"  输出长度: {len(full_response)} 字符")    

    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}⚠️ 用户中断{Style.RESET_ALL}")
        sys.exit(0)

    except Exception as e:
        print(f"\n{Fore.RED}❌ 错误: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()