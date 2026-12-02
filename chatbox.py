import ollama
import streamlit as st

client = ollama.Client(host="http://localhost:11434")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

st.title("ChatBox")

st.divider()

prompt = st.chat_input("请输入你的问题")

if prompt:
    # 问题加入历史记录
    st.session_state["messages"].append({"role": "user", "content": prompt})

    for message in st.session_state["messages"]:
        st.chat_message(message['role']).markdown(message['content'])

    with st.spinner("AI思考中..."):
        # 问模型
        response = client.chat(model="deepseek-r1:1.5b", messages=[{"role": "user", "content": prompt}])
        # 把模型回复存在历史缓存
        st.session_state["messages"].append({"role": "assistant", "content": response["message"]["content"]})
        # 页面中渲染
        st.chat_message("assistant").markdown(response["message"]["content"])