import streamlit as st
from summarizer import summarize
from file_handler import read_txt, read_pdf

st.title("Text Summarizer")

# File upload
uploaded_file = st.file_uploader("Upload TXT or PDF", type=["txt", "pdf"])

text = ""

if uploaded_file is not None:

    if uploaded_file.type == "text/plain":
        text = read_txt(uploaded_file)

    elif uploaded_file.type == "application/pdf":
        text = read_pdf(uploaded_file)

# OR manual input
text_input = st.text_area("Or paste text here")

if text_input:
    text = text_input

num_sentences = st.slider("Number of sentences", 1, 15, 5)

if st.button("Generate Summary"):

    if text.strip() == "":
        st.write("Please upload a File or Enter text")

    else:
        summary = summarize(text, num_sentences)

        st.subheader("Summary")

        for s in summary:
            st.write("- ", s)
