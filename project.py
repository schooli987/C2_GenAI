
import streamlit as st
from groq import Groq

# -----------------------------------
# Configure Groq API
# -----------------------------------

client = Groq(
    api_key="your_api_key_here"
)

# -----------------------------------
# Streamlit Page Config
# -----------------------------------

st.set_page_config(
    page_title="AI Study Notes Generator",
    page_icon="📘"
)

# -----------------------------------
# App Title
# -----------------------------------

st.title("📘 AI Study Notes Generator")

st.write("Generate AI-powered study notes instantly")

# -----------------------------------
# User Inputs
# -----------------------------------

topic = st.text_input(
    "Enter Topic",
    placeholder="Example: Photosynthesis"
)

difficulty = st.selectbox(
    "Choose Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

length = st.selectbox(
    "Choose Notes Length",
    [
        "Short",
        "Medium",
        "Detailed"
    ]
)

format_type = st.selectbox(
    "Choose Notes Format",
    [
        "Paragraph",
        "Bullet Points",
        "Step-by-Step"
    ]
)

examples = st.radio(
    "Include Examples?",
    [
        "Yes",
        "No"
    ]
)

# -----------------------------------
# Generate Notes
# -----------------------------------

if st.button("Generate Notes"):

    if topic.strip() == "":
        st.warning("Please enter a topic")

    else:

        prompt = f"""
        Create study notes on the topic: {topic}

        Difficulty Level: {difficulty}

        Notes Length: {length}

        Notes Format: {format_type}

        Include Examples: {examples}

        Keep the notes clear, well-structured, and student friendly.
        """

        with st.spinner("Generating Study Notes..."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an intelligent AI teacher."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1000
            )

            notes = response.choices[0].message.content

        st.success("Study Notes Generated Successfully")

        st.text_area(
            "Generated Study Notes",
            notes,
            height=400
        )