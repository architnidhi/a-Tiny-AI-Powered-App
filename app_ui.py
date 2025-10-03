import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("🤖 Tiny AI Q&A Bot")

question = st.text_input("Ask me anything:")
if st.button("Ask"):
    if question:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": question}],
            max_tokens=150
        )
        st.write(response.choices[0].message.content.strip())
