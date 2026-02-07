import streamlit as st
from utils import explain_and_fix

st.set_page_config(page_title="AI Code Helper",layout="wide")

st.title("💻 AI Code Explainer + Bug Fixer")
st.write("Paste your Python code below and let AI explain + fix it.")

# code input

code_input = st.text_area("✍ Enter your Python code:", height=250)

# button

if st.button("🚀 Explain & Fix Code"):

    if code_input.strip() == "":
        st.warning("⚠ Please paste some code first!")

    else:
        with st.spinner("Analyzing your code..."):
            result = explain_and_fix(code_input)

        st.success("✅ Done! Here is the AI response:")
        st.markdown(result)