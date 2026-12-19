import streamlit as st
import Groq

st.set_page_config(page_title = "myapp_llm", layout = "centered" )
st.title("AI Interview Assistent")
st.caption("Lunched by Vinayaka V")
st.caption("This aplication generaters Questions and Answers for interviews")
role = st.selectbox("job roll", ["Python Developer ", "ML Developer", "Data Analyst", "Software engineer", "DevOps Engineer", "Network Engineer"])
