import streamlit as st
from groq import Groq

st.set_page_config(page_title = "Ai_Interview_Assistent")
st.title("AI INTERVIEW ASSISTENT")
st.caption("Created by Mohammed Askar A")

role = st.selection("Job role",["Python developer","Java developer",'Data Analyst","Full stack developer"])
