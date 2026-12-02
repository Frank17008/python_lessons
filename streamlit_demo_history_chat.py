import streamlit as st
import time

if "count" not in st.session_state:
    st.session_state["count"] = 1

if "message" not in st.session_state:
    st.session_state["message"] = []

st.title("测试标题")

st.divider()

prompt = st.chat_input("请输入你的问题:")

if prompt:
    st.session_state['message'].append({"role": "user", "content": prompt})
    # 渲染历史对话记录
    for i in st.session_state['message']:
        st.chat_message(i['role']).markdown(f"{i['content']}")

    with st.spinner("思考中..."):
        time.sleep(1)
        response = f"我知道{st.session_state['count']}"
        # AI回答追加到历史中
        st.session_state['message'].append({"role": "assistant", "content": response})
        st.session_state['count'] += 1
        # 渲染到页面
        st.chat_message("assistant").markdown(response)
