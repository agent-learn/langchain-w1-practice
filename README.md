# LangChain W1 Practice

第一周 LangChain 基础练习代码仓库。

## 环境配置

1. 克隆仓库：
bash

git clone https://github.com/你的用户名/langchain-w1-practice.git

cd langchain-w1-practice

2. 创建虚拟环境：

python -m venv venv

source venv/bin/activate  # macOS/Linux

或
venv\Scripts\activate     # Windows

3. 安装依赖：

pip install -r requirements.txt

4. 配置环境变量：
在项目根目录创建 `.env` 文件，写入：
DEEPSEEK_API_KEY=你的API密钥

## 目录结构

| 文件夹 | 主题 | 包含文件 |
|--------|------|----------|
| day1 | Prompt + Model | async_demo.py  deepseek_stream.py  deepseek_token_counter.py  type_hints_demo.py |
| day2 | Chain | decorator_basics.py  exception_demo.py  llm_cli.py  pathlib_demo.py |
| day3 | Memory | Chain.py  Model.py  PromptTemplate.py  langchain_llm_cli.py |
| day4 | Tool + Agent | agent_basic.py  agent_advanced.py  test_agent.py  log_with_config.py  logging_basic.py ... |
## 运行方式

cd day1

python chat_model_demo.py

## 学习路线

- Day 1: 了解 LangChain 的基本概念，学习如何使用 Prompt Template 和 Model I/O
- Day 2: 学习 Chain 的概念，掌握 LLMChain 和 SequentialChain
- Day 3: 学习 Memory 组件，实现对话历史记忆
- Day 4: 学习 Tool 和 Agent，让 LLM 具备调用外部工具的能力
- Day 5: 整理代码到 GitHub，学习 Retriever 概念
