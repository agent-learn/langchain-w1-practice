import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from langchain.tools import tool
from typing import List

from tools_decorator import get_current_time,get_weather

def register_all_tools() -> List:
    """注册所有可用工具"""
    tools=[
        get_current_time,
        get_weather,
    ]
    return tools

def list_tools(tools: List):
    """列出所有工具的信息"""
    print("="*80)
    print(f"{'工具名称':<25} {'工具描述':<55}")
    print("="*80)
    for tool in tools:
        desc=tool.description[:52] + "..." if len(tool.description)>55 else tool.description
        print(f"{tool.name:<25} {desc:<55}")
    print("="*80)

if __name__ == '__main__':
    all_tools = register_all_tools()
    list_tools(all_tools)