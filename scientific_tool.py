import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
import os

# Load environment variables
load_dotenv()

# Initialize model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# Streamlit UI
st.title("🔬 Scientific Facts for Kids")

st.write("Learn fun science facts with AI!")

# Topic selection
topic = st.selectbox(
    "Choose a science topic:",
    ["Space", "Animals", "Plants", "Ocean", "Human Body"]
)

# Difficulty level
difficulty = st.selectbox(
    "Select difficulty level:",
    ["Easy", "Medium", "Fun"]
)

# Prompt template
template = """
You are a fun science teacher for kids aged 8-12.

Explain a scientific fact about {topic}.

Difficulty level: {difficulty}

Rules:
- Use simple language
- Maximum 3 sentences
- Add one emoji
"""

prompt = PromptTemplate(
    input_variables=["topic", "difficulty"],
    template=template
)

# Button
if st.button("Generate Science Fact 🚀"):

    final_prompt = prompt.format(
        topic=topic,
        difficulty=difficulty
    )

    response = llm.invoke(final_prompt)

    st.subheader("🌟 Fun Fact")
    st.write(response.content)
