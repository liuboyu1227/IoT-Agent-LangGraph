import pandas as pd
from langchain.tools import tool
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ================= 工具 1：结构化日志查询 =================
@tool
def analyze_device_log(device_id: str) -> str:
    """分析指定物联网设备的结构化日志，返回最高温度和异常次数。"""
    try:
        df = pd.read_csv("iot_logs.csv")
        device_data = df[df["device_id"] == device_id]
        if device_data.empty:
            return f"未找到设备 {device_id} 的记录。"

        max_temp = device_data["temperature"].max()
        errors = len(device_data[device_data["status"] == "error"])
        return f"【数据查询结果】设备 {device_id}：最高温度 {max_temp}°C，发生异常 {errors} 次。"
    except Exception as e:
        return f"读取日志失败: {str(e)}"


# ================= 工具 2：RAG 知识库检索 =================

embeddings = OllamaEmbeddings(model="nomic-embed-text")

with open("manual.txt", "r", encoding="utf-8") as f:
    text = f.read()

# 新增：将长文本切分成小块（Chunking），大幅提升检索精度！
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,       # 每块最多50个字
    chunk_overlap=10     # 块与块之间重叠10个字，防止上下文断裂
)
chunks = text_splitter.split_text(text)

# 重点：把 collection_name 改成 iot_manual_v2，避免读取旧的错误缓存！
vectorstore = Chroma.from_texts(chunks, embeddings, collection_name="iot_manual_v2")

@tool
def search_manual(query: str) -> str:
    """当用户询问设备如何维修、故障排查步骤时，你必须使用此工具去查询维修手册。"""
    # 检索最相似的2个块
    docs = vectorstore.similarity_search(query, k=2)
    # 把查到的结果拼起来返回
    result_text = "\n".join([doc.page_content for doc in docs])
    return f"【手册检索结果】\n{result_text}"