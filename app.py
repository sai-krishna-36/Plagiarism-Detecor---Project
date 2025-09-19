import streamlit as st
from src.parsers import extract_text
from src.utils import compare_documents, report

st.title("📄 Plagiarism Detector")

file1 = st.file_uploader("Upload first document", type=["txt", "pdf", "docx"])
file2 = st.file_uploader("Upload second document", type=["txt", "pdf", "docx"])

if file1 and file2:
    # Save temporary files
    with open("temp1", "wb") as f:
        f.write(file1.getbuffer())
    with open("temp2", "wb") as f:
        f.write(file2.getbuffer())

    text1 = extract_text("temp1")
    text2 = extract_text("temp2")

    result = compare_documents(text1, text2)

    st.subheader("🔍 Plagiarism Report")
    st.text(report(result))