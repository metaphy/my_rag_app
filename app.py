import streamlit as st
from util.gen_ai_model import create_model, get_prompt
from util.query_chroma_db import query_data

# model = create_model()
# question = "AI在自动生成图像方面的进展"
# query = query_data(question)
# prompt = get_prompt(question, query)
# print(prompt)
# response = model.generate_content(prompt)
# print('-=---=---=---=---=---=---=---=---=---=---=---=---=--')
# print(response.text)
#============================================================

print('print again??????')

st.set_page_config(page_title="科技新闻知识库RAG应用")
st.header("科技新闻知识库RAG应用")

if "messages" not in st.session_state.keys():
    st.session_state.messages = [
        {"role": "assistant", "content": "请开始提问"}
    ]

if "model" not in st.session_state.keys():
    st.session_state.model = []

# 提示用户输入问题，并将问题添加到消息历史记录
if question := st.chat_input("Your question"): 
    st.session_state.messages.append({"role": "user", "content": question})

# 显示此前的问答记录
for message in st.session_state.messages: 
    with st.chat_message(message["role"]):
        st.write(message["content"])

if len(st.session_state.model) == 0: 
    model = create_model()
    st.session_state.model.append(model)

# query = query_data(question)
# prompt = get_prompt(question, query)

# print(prompt)

# response = st.session_state.model[-1].generate_content(prompt)

response = 'well done'
 
# 生成回答
if st.session_state.messages[-1]["role"] != "assistant": 
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            #response = 'This is a good question'
            st.write(response)
            message = {"role": "assistant", "content": response}
            st.session_state.messages.append(message)



 
