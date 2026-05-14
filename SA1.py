import streamlit as st

st.set_page_config(
    page_title="Advanced AI Q&A Bot",
    page_icon="🤖"
)
st.title("Advanced AI Q&A Bot")

st.write("Ask questions using Generative AI")
question = st.text_area(
    "Enter Your Question",
    placeholder="What is Artificial Intelligence?"
)

difficulty = st.selectbox(
    "Choose Explanation Style",
    [
        "Simple",
        "Detailed",
        "Professional",
        "Beginner Friendly",
        "Advanced",
        "Short Summary"
    ]
)
length = st.selectbox(
    "Choose Answer Length",
    [
        "Very Short",
        "Short",
        "Medium",
        "Long"
    ]
)
examples = st.radio(
    "Include Examples?",
    [
        "Yes",
        "No"
    ]
)

generate = st.button("Generate Answer")