import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from dotenv import load_dotenv
#load_dotenv()
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))
from langchain.agents import create_agent
# ,AgentExecutor
from langchain_openai import ChatOpenAI
#from langchain_community.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate
from langchain.tools import tool
from langchain_core.messages import SystemMessage,HumanMessage
from typing import List,Dict,Any
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('agent.log',encoding='utf-8')
    ]
)
logger=logging.getLogger('agent')

from tools_decorator import get_current_time,get_weather

@tool
def calculator(expression: str) -> str:
    """
    计算数学表达式。
    
    参数:
        expression: 数学表达式字符串，如 "2 + 3 * 4"、"sqrt(16)"、"sin(pi/2)"
        
    返回:
        计算结果
    """
    try:
        import math
        allowed_names={
            k: v for k,v in math.__dict__.items()
            if not k.startswith("__")
        }
        allowed_names.update({"abs": abs,"round": round,"__builtins__": None})

        result=eval(expression,{"__builtins__": None},allowed_names)
        return f"计算结果：{result}"
    except Exception as e:
        return f"计算错误：{str(e)}"

@tool
def log_message(level: str,message: str) -> str:
    """
    记录一条日志消息。
    
    参数:
        level: 日志级别 (debug/info/warning/error/critical)
        message: 日志内容
        
    返回:
        确认信息
    """
    levels={
        'debug': logger.debug,
        'info': logger.info,
        'warning': logger.warning,
        'error': logger.error,
        'critical': logger.critical,
    }

    level=level.lower().strip()
    if level not in levels:
        return f"不支持的级别：{level}"

    levels[level](message)
    return f"已记录 [{level.upper()}] 日志"

class AdvancedAgent:

    def __init__(self):
        self.tools=self._setup_tools()
        self.llm=self._setup_llm()
        """ self.memory=ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        ) 已被移除，以下为手动维护"""
        self.memory: List = []
        self.executor=self._create_executor()

    def _setup_tools(self) -> List:
        """设置工具列表"""
        return [
            get_current_time,
            get_weather,
            calculator,
            log_message,
        ]

    def _setup_llm(self):
        """设置语言模型"""
        return ChatOpenAI(
            model="deepseek-chat",
            temperature=0.1,
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com/v1",
        )

    def _create_executor(self):

        system_prompt = """你是一个智能助手，拥有以下能力：
1. 查询全球各城市的时间
2. 查询全球各城市的天气
3. 进行数学计算
4. 记录日志信息

使用规则：
- 一次只做一件事
- 如果需要多个信息，分步查询
- 如果工具调用失败，重试或换一种方式
- 始终用中文回答用户问题

可用工具：
{tools}

响应格式：
Thought: 分析当前情况
Action: 工具名称
Action Input: 输入参数
Observation: 工具返回结果
...（重复）
Thought: 总结
Final Answer: 最终回答"""

        #prompt=PromptTemplate.from_template(system_prompt)

        agent=create_agent(
            model=self.llm,
            tools=self.tools,
            system_prompt=system_prompt,
        )

        return agent
        """ AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=15,
            early_stopping_method="generate",
        ) """

    def chat(self,user_input: str) -> str:
        """与 Agent 对话"""
        try:
            # history=self.memory.load_memory_variables({})

            """ response=self.executor.invoke({
                "input": user_input,
                "chat_history": history.get("chat_history",[]),
            })

            self.memory.save_context(
                {"input": user_input},
                {"output": response['output']}
            ) 

            return response['output']
            """
            """ response=self.executor.invoke({
                "messages": [("user",user_input)],
                "chat_history": history.get("chat_history",[]),
            })

            answer=response["messages"][-1].content

            self.memory.save_context(
                {"input": user_input},
                {"output": answer}
            ) """

            all_memory=self.memory+[("user",user_input)]
            response= self.executor.invoke({"messages": all_memory})
            answer=response["messages"][-1].content

            self.memory.append(("user",user_input))
            self.memory.append(("assistant",answer))

            return answer

        except Exception as e:
            logger.error(f"Agent 执行出错：{str(e)}")
            return f"抱歉，处理您的问题时出现了错误：{str(e)}"

    def clear_memory(self):
        self.memory=[]

def interactive_chat():
        """交互式聊天"""
        agent=AdvancedAgent()

        print("🤖 Agent 聊天机器人已启动")
        print("输入 'quit' 退出，输入 'clear' 清除记忆")
        print("-"*60)

        while True:
            user_input=input("\n👤 你：").strip()

            if user_input.lower() == 'quit':
                print("再见！")
                break
            elif user_input.lower() == 'clear':
                agent.memory.clear()
                print("记忆已清除")
                continue

            print("🤖 Agent 思考中...")
            response=agent.chat(user_input)
            print(f"🤖 Agent：{response}")

if __name__ == '__main__':
    agent=AdvancedAgent()
    print(agent.chat("东京现在几点了？天气如何？"))

    #interactive_chat()