import pandas as pd
import random
from datetime import datetime, timedelta

# 1. 生成日志 CSV
data = []
start_time = datetime.now() - timedelta(days=1)
for i in range(100):
    data.append({
        "timestamp": (start_time + timedelta(minutes=i*10)).strftime("%Y-%m-%d %H:%M:%S"),
        "device_id": random.choice(["DEV-001", "DEV-002", "DEV-003"]),
        "temperature": round(random.uniform(20.0, 95.0), 1),
        "status": random.choice(["normal", "normal", "normal", "warning", "error"])
    })
df = pd.DataFrame(data)
df.to_csv("iot_logs.csv", index=False)

# 2. 生成维修手册 TXT (为 RAG 准备数据)
manual_content = """工业设备维修手册：
- 当设备温度超过 85 度时，说明散热系统出现严重故障，请立即停机并检查风扇。
- 如果设备发生 error 异常超过 3 次，请检查供电电压是否稳定。
- 关于 DEV-002 设备，如果连续报警，大概率是主板电容老化，建议更换主板。"""

with open("manual.txt", "w", encoding="utf-8") as f:
    f.write(manual_content)

print("✅ 数据生成完毕：文件夹里出现了 iot_logs.csv 和 manual.txt")