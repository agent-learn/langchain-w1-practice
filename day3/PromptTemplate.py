from langchain_core.prompts import PromptTemplate

template="""你是一名{role}。
请用{language}解释以下概念：{concept}
要求：通俗易懂，不超过100字。"""

prompt=PromptTemplate(
    input_variables=["role","language","concept"],
    template=template
)

filled_prompt=prompt.format(
    role="资深程序员",
    language="中文",
    concept="git merge"
)
print(filled_prompt)
