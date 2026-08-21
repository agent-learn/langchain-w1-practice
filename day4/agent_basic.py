import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from dotenv import load_dotenv
#load_dotenv()
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))
from langchain.agents import create_agent
#from langchain.agents import AgentExecutor

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain.tools import tool
from typing import List
import logging

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)

from tools_decorator import get_current_time,get_weather

@tool
def log_message(level: str,message: str) -> str:
    """
    记录一条日志消息。
    
    参数:
        level: 日志级别，可选值：debug, info, warning, error, critical
        message: 要记录的日志消息内容
        
    返回:
        日志记录成功的确认信息
    """
    level_map={
        'debug':logger.debug,
        'info':logger.info,
        'warning':logger.warning,
        'error':logger.error,
        'critical':logger.critical,
    }

    level=level.lower().strip()
    if level not in level_map:
        return f"不支持的日志级别：{level}。支持：{', '.join(level_map.keys())}"

    level_map[level](message)
    return f"成功记录 [{level.upper()}] 日志：{message}"

def create_agent1():
    """创建并返回 Agent Executor"""

    tools: List=[
        get_current_time,
        get_weather,
        log_message,
    ]

    llm=ChatOpenAI(
        model="deepseek-chat",
        temperature=0,
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com/v1",
    )

    template="""你是一个有帮助的AI助手，可以使用各种工具来回答问题。

你有以下工具可用：
{tools}

工具名称：[工具名称]
工具描述：[工具描述]

请严格按照以下格式回答：

Question: 用户提出的问题
Thought: 你需要考虑接下来做什么
Action: 工具名称
Action Input: 工具的输入参数
Observation: 工具返回的结果
...（这个循环可以重复多次）
Thought: 我现在有了最终答案
Final Answer: 对用户的最终回答

开始！

Question: {input}
Thought: {agent_scratchpad}"""

    #prompt=PromptTemplate.from_template(template)

    agent=create_agent(
        model=llm,
        tools=tools,
        system_prompt=template,
    )

    """ agent_executor=AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=10,
        early_stopping_method="generate",
    ) """

    #return agent_executor
    return agent

def main():
    agent_executor=create_agent1()

    test_queries=[
        "伦敦现在几点？",
        "北京的天气怎么样？",
        "记录一条信息日志，内容是'Agent测试开始'",
        "伦敦现在几点，天气怎么样？",
    ]

    for query in test_queries:
        print("\n"+"="*80)
        print(f"用户提问：{query}")
        print("="*80)

        try:
            #response=agent_executor.invoke({"input":query})
            #print(f"\n最终回答：{response['output']}")
            response=agent_executor.invoke({"messages":[("user",query)]})
            final_answer=response["messages"][-1].content
            print(f"\n最终回答：{final_answer}")
        except Exception as e:
            print(f"执行出错：{str(e)}")

if __name__ == '__main__':
    main()


