import streamlit as st
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

st.set_page_config(page_title="AI PDF Chatbot")

st.title("📄 AI PDF Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    loader = PyPDFLoader("temp.pdf")
    documents = loader.load()

    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200
    )

    texts = text_splitter.split_documents(documents)

    full_text = " ".join([doc.page_content for doc in texts])

    st.success("PDF Loaded Successfully!")

    user_question = st.text_input("Ask a question from the PDF")

    if user_question:

        answer_found = False

        for sentence in full_text.split("."):

            if any(word.lower() in sentence.lower() for word in user_question.split()):

                st.write("🤖 Answer:")
                st.write(sentence)

                answer_found = True

                break

        if not answer_found:

            st.write("🤖 Answer:")
            st.write("Sorry, no relevant answer found in the PDF.")