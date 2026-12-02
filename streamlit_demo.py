import streamlit as st
import time



st.title("测试标题")

st.divider()

prompt = st.chat_input("请输入你的问题:")



if prompt:
    st.chat_message("user").markdown(prompt)

    # AI回答  这种没法保存历史对话
    with st.spinner("思考中..."):
        time.sleep(1)
        st.chat_message("assistant").markdown("我知道")