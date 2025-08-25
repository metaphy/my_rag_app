import streamlit as st
from util.gen_ai_model import create_model, get_prompt
from util.query_chroma_db import query_data

#============================================================
st.set_page_config(page_title="科技新闻知识库RAG应用")
st.header("科技新闻知识库RAG应用")

@st.cache_resource
def get_model():
    """Cache the model to prevent reloading"""
    return create_model()

if "messages" not in st.session_state.keys():
    st.session_state.messages = [
        {"role": "assistant", "content": "请开始你的提问..."}
    ]

if "model" not in st.session_state.keys():
    st.session_state.model = get_model()

# 提示用户输入问题，并将问题添加到消息历史记录
if question := st.chat_input("Your question"): 
    st.session_state.messages.append({"role": "user", "content": question})

# 显示此前的问答记录
for message in st.session_state.messages: 
    with st.chat_message(message["role"]):
        st.write(message["content"])

if question and question.strip() != "": 
    query = query_data(question)
    prompt = get_prompt(question, query)
    print(prompt)

    response = st.session_state.model.generate_content(prompt)

    if st.session_state.messages[-1]["role"] != "assistant": 
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                st.write(response.text)
                message = {"role": "assistant", "content": response.text}
                st.session_state.messages.append(message)



 
