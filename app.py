import streamlit as st

from llm_client import summarize_text

st.write("测试成功")

st.title("AI智能总结助手")


text = st.text_area(
    "请输入需要总结的内容",
    height=300
)


if st.button("开始总结"):

    if text:

        with st.spinner("AI正在思考..."):

            result = summarize_text(text)

            st.write(result)

    else:

        st.warning("请输入内容")