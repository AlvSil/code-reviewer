import streamlit as st
from code_analyzer import analyze_code

st.title("AI Code Reviewer Tool")
st.markdown(
    """
    <p style='white-space: normal;'>
    This tool will review the provided code snippet, it will return suggestions 
    for best practices, bug fixing, and improvements (performance, readability, maintainability).
    </p>
    """,
    unsafe_allow_html=True
)

code_input = st.text_area("Paste your code snippet here")

if st.button("Analyze Code"):
    if code_input.strip() == "":
        st.warning("Please enter some code to analyze")
    else:
        suggestions = analyze_code(code_input)
        st.subheader("AI Suggestions")
        st.markdown(suggestions)