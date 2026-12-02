import ollama

client = ollama.Client(host="http://localhost:11434")

# 列出可用的模式列表
print(client.list())

# 显示模型详细信息
print(client.show("deepseek-r1:1.5b"))

# 正在运行的模型
print(client.ps())

# 给模型提问
response = client.chat(
    model="deepseek-r1:1.5b",
    messages=[{"role": "user", "content": "你是谁?"}])

print(response["message"]["content"])
