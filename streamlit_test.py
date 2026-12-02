# streamlit python的一个框架,快速构建交互网页

import streamlit as st
import time

st.title("Test Title")



# 分割线
st.divider()

# 聊天输入框
name = st.chat_input("请输入名称")

if name:
    st.write(f"你好: {name}")

# 等待提示框
with st.spinner("思考中"):
    time.sleep(5)
    st.write("思考完成")



# 消息容器  不同角色有不同图标和颜色
# 角色: user, assistant, ai, human
st.chat_message('user').markdown("你是谁?")
st.chat_message('assistant').markdown("我是你的智能助理")
