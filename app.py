import streamlit as st
from code_analyzer import analyze_code

st.title("AI Code Suggestion Tool (PLAN B)")

code_input = st.text_area("Paste your code snippet here:")

if st.button("Analyze Code"):
    if code_input.strip() == "":
        st.warning("Please enter some code to analyze!")
    else:
        suggestions = analyze_code(code_input)
        st.subheader("AI Suggestions:")
        st.text(suggestions)
