from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver

# 导入工具
from tools import analyze_device_log, search_manual


# 1. 定义 State（记忆共享池）
class IoTAgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


# 2. 连接本地 Ollama 大脑
llm = ChatOpenAI(
    model="qwen2.5:7b",
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    temperature=0
)

# 3. 绑上两个工具
tools = [analyze_device_log, search_manual]
llm_with_tools = llm.bind_tools(tools)


# 4. 定义思考节点
def agent_node(state: IoTAgentState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


# 5. 建图
builder = StateGraph(IoTAgentState)
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition, ["tools", END])
builder.add_edge("tools", "agent")

# 6. 加入断点续跑机制，并打包
checkpointer = MemorySaver()
graph = builder.compile(checkpointer=checkpointer)

# 7. 测试运行
if __name__ == "__main__":
    config = {"configurable": {"thread_id": "user_001"}}

    print("====== 开始测试 1：查数据 ======")
    res1 = graph.invoke({"messages": [("user", "帮我查一下 DEV-002 这台设备的最高温度和异常次数。")]}, config=config)
    print(f"🤖 Agent回复: {res1['messages'][-1].content}\n")

    print("====== 开始测试 2：查 RAG 手册 ======")
    res2 = graph.invoke({"messages": [("user", "请查阅维修手册，如果 DEV-002 连续报警，应该怎么修？")]}, config=config)
    print(f"🤖 Agent回复: {res2['messages'][-1].content}\n")