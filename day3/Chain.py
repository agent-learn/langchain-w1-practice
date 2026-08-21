from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
#load_dotenv()
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))
from langchain_core.prompts import PromptTemplate

#from langchain.chains import LLMChain
#chain = LLMChain(llm=llm,prompt=prompt)

llm=ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    temperature=0.7
)

template="""你是一名{role}。
请用{language}解释以下概念：{concept}
要求：通俗易懂，不超过100字。"""

""" prompt=PromptTemplate(
    input_variables=["role","language","concept"],
    template=template
)

chain = prompt | llm
result=chain.invoke({
    "role":"资深程序员",
    "language":"中文",
    "concept":"git merge"
})
print(result.content) """

translation_template = """请将以下{source_lang}句子翻译成{target_lang}，并给出语法点评：

原文：{text}

请按以下格式回复：
【翻译】...
【语法点评】..."""

prompt=PromptTemplate(
    input_variables=["source_lang","target_lang","text"],
    template=translation_template
)

trans_chain= prompt | llm



result=trans_chain.invoke({
    "source_lang": "中文",
    "target_lang": "英语",
    "text": "我今天学习了Git的基本操作"
})
print(result.content)