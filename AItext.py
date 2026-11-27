from google import genai
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()
Client=genai.Client(
    api_key=os.getenv("gemini_api_key")
)




ques = st.text_input("Enter summary")
prompt = "You are a summarizer. Summarize the given summary into proper form:\n\n"

if st.button("submit"):
    if ques.strip():
        try:
            with st.spinner("Generating..."):
                res = Client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt+ques,
                )
            st.write("AI Answer:", res.text)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter some text first.")