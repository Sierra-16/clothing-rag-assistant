import streamlit as st
from rag import RagService
st.title("RAG知识问答库")
st.write("欢迎使用RAG知识问答库")


if "message" not in st.session_state:
    st.session_state["message"] = [{"role": "assiant", "content": "你好!我是RAG知识问答库的智能助手。请问有什么我可以帮助你的吗?"}]

for msg in st.session_state["message"]:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user", "content": prompt})
    # 这里调用RAG服务进行问答
    with st.spinner("智能助手正在思考..."):
       res = RagService().chain.invoke(prompt)
       st.chat_message("assistant").write(res)
       st.session_state["message"].append({"role": "assistant", "content": res})
