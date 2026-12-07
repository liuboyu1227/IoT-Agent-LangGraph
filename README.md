# IoT Intelligent Ops Agent
(基于 LangGraph 与本地大模型的物联网运维 Agent)

## 📖 项目简介 (Introduction)
针对工业物联网场景下设备日志繁杂、数据隐私敏感的问题，开发了一款完全本地化部署的智能运维 Agent。用户可通过自然语言交互，Agent 会自主判断并调用相应工具（查数据库/查维修手册）进行故障诊断。

## 🛠️ 技术栈 (Tech Stack)
- **大模型开发框架**: LangChain, LangGraph
- **本地大模型推理**: Ollama (Qwen2.5:7b, nomic-embed-text)
- **向量数据库**: Chroma
- **数据处理**: Pandas
- **核心机制**: RAG (检索增强生成), Function Calling, Checkpointer (断点续跑)

## ✨ 核心功能 (Features)
1. **多源工具链路由 (Function Calling)**：
   - 结构化数据查询：通过 Pandas 读取本地 CSV 日志，统计设备最高温度与异常频次。
   - 非结构化知识检索 (RAG)：通过 Chroma 检索本地维修手册，解决大模型幻觉。
2. **状态机编排 (LangGraph)**：显式定义 StateGraph 与条件边，实现“模型思考 -> 工具路由 -> 总结输出”的稳定闭环。
3. **工程容错**：接入 MemorySaver 实现多轮对话及任务中断后的断点续跑。

## 🚀 快速启动 (Quick Start)
1. 安装依赖：`pip install langchain langgraph langchain-community chromadb pandas`
2. 启动本地模型：`ollama run qwen2.5:7b` 
3. 生成模拟数据：`python generate_data.py`
4. 运行 Agent：`python main.py`
