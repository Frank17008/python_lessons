import os

from langchain_util import get_response
import streamlit as st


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
        response = get_response(prompt, os.getenv("DASHSCOPE_API_KEY", ""))
        # 把模型回复存在历史缓存
        st.session_state["messages"].append({"role": "assistant", "content": response})
        # 页面中渲染
        st.chat_message("assistant").markdown(response)