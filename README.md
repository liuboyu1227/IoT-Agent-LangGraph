# 🤖 IoT Intelligent Ops Agent
**(基于 LangGraph 与本地大模型的物联网智能运维 Agent)**

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-Enabled-green.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-orange.svg)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-black.svg)
![Chroma](https://img.shields.io/badge/Chroma-Vector_DB-red.svg)

## 📖 项目简介 (Introduction)
针对工业物联网场景下设备日志繁杂、数据隐私敏感的痛点，本项目搭建了一款完全本地化部署的智能运维 Agent。
用户可通过自然语言提问，Agent 会自主判断并路由，选择调用数据分析工具（Pandas）或检索维修知识库（RAG），完成设备故障诊断，**全程数据不出内网**。

## 🛠️ 技术栈 (Tech Stack)
- **Agent 编排框架**：LangChain, LangGraph
- **本地大模型**：Ollama (Qwen2.5 7B)
- **嵌入模型**：nomic-embed-text
- **向量数据库**：Chroma
- **数据处理**：Pandas
- **核心机制**：工具调用 (Function Calling)、RAG 检索增强、状态图流转 (StateGraph)、状态持久化

## ✨ 核心功能 (Features)
1. **多源工具路由 (Function Calling)**：
   - **结构化日志查询**：基于 Pandas 读取本地 CSV 设备日志，自动统计设备极值与异常频次，辅助定位故障趋势。
   - **非结构化知识检索 (RAG)**：引入 Chroma 向量库检索私有维修手册，补充专业知识，有效缓解大模型“幻觉”。
2. **状态机编排 (LangGraph)**：
   - 显式定义 `StateGraph` 与条件边 (Conditional Edges)，形成「模型思考 → 工具路由 → 结果汇总」的稳定闭环。
   - 支持根据工具执行结果，多次迭代调用，直至生成最终诊断报告。
3. **状态持久化 (State Persistence)**：
   - 使用 `MemorySaver` 保存 Agent 运行状态，支持多轮对话上下文记忆，以及任务中断后的状态恢复（断点续跑）。

## 🔄 Agent 工作流示例 (Workflow Example)
- **用户提问**：*“帮我查一下 DEV-002 设备的最高温度，并根据手册给出维修建议。”*
- **Agent 执行流**：
  1. **模型思考**：识别用户意图包含“查数据”与“查手册”。
  2. **工具路由 (Action 1)**：调用 `analyze_device_log` 工具，Pandas 返回 *“最高温度 93.2°C，异常 7 次”*。
  3. **工具路由 (Action 2)**：调用 `search_manual` 工具，RAG 返回 *“连续报警大概率是主板电容老化，建议更换主板”*。
  4. **结果汇总 (Answer)**：大模型整合两个工具的输出，生成最终的智能诊断报告。

## 🚀 快速启动 (Quick Start)

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动本地大模型 (需提前安装 Ollama，并在后台保持运行)
ollama run qwen2.5:7b
ollama pull nomic-embed-text

# 3. 生成模拟 IoT 日志数据
python generate_data.py

# 4. 运行 Agent 测试
python main.py
