import streamlit as st
from groq import Groq

# -----------------------------------
# Configure Groq API
# -----------------------------------

client = Groq(
    api_key="YOUR_API_KEY"
)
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
if generate:

    if question.strip() == "":
        st.warning("Please enter a question")

    else:

        prompt = f"""
        Question:
        {question}

        Explain in {difficulty} style.

        Answer Length: {length}

        Include Examples: {examples}

        Keep the explanation clear, engaging, and understandable.
        """

        st.success("Prompt Created Successfully")

        st.text_area(
            "Generated Prompt",
            prompt,
            height=250
        )
