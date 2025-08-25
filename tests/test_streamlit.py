# command:
#     streamlit run tests/test_streamlit.py
import streamlit as st

st.set_page_config(page_title="科技新闻知识库RAG应用")
st.header("科技新闻知识库RAG应用")

if "messages" not in st.session_state.keys():
    st.session_state.messages = [
        {"role": "assistant", "content": "请开始提问"}
    ]

# 提示用户输入问题，并将问题添加到消息历史记录
if prompt := st.chat_input("Your question"): 
    st.session_state.messages.append({"role": "user", "content": prompt})

# 显示此前的问答记录
for message in st.session_state.messages: 
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 生成回答
if st.session_state.messages[-1]["role"] != "assistant": 
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = 'This is a good question'
            st.write(response)
            message = {"role": "assistant", "content": response}
            st.session_state.messages.append(message)

