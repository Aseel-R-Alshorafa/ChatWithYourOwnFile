import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from data_ingestion import ingest_folder
from chat import execute_chain_with_memory, chain


load_dotenv()

COLLECTION_NAME = "palestinian_cities"
PERSIST_DIRECTORY = "chroma_db"


st.set_page_config(
    page_title="Chat With Your File",
    page_icon="📄",
)

st.title("📄 Chat With Your File")


def save_uploaded_file(uploaded_file) -> str:
    temp_dir = tempfile.mkdtemp()
    file_path = Path(temp_dir) / uploaded_file.name

    with open(file_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return temp_dir


uploaded_file = st.file_uploader(
    "Upload a file",
    type=["txt", "pdf", "docx"],
)

if uploaded_file:
    if st.button("Process file"):
        with st.spinner("Reading and storing file in vector database..."):
            folder_path = save_uploaded_file(uploaded_file)

            ingest_folder(
                folder_path=folder_path,
                collection_name=COLLECTION_NAME,
                persist_directory=PERSIST_DIRECTORY,
            )

            st.session_state.file_processed = True

        st.success("File processed successfully. You can now chat with it.")


if "messages" not in st.session_state:
    st.session_state.messages = []

if "file_processed" not in st.session_state:
    st.session_state.file_processed = False


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


question = st.chat_input("Ask a question about your uploaded file...")

if question:
    if not st.session_state.file_processed:
        st.warning("Please upload and process a file first.")
        st.stop()

    st.session_state.messages.append({
        "role": "user",
        "content": question,
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = execute_chain_with_memory(chain, question)
            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
    })