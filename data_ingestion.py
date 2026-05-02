from pathlib import Path
from typing import Iterable
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


SUPPORTED_PATTERNS = ["**/*.txt", "**/*.docx", "**/*.pdf"]


def create_vector_db(
    collection_name: str,
    persist_directory: str = "chroma_db",
) -> Chroma:
    embeddings = OpenAIEmbeddings()

    return Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=persist_directory,
    )


def create_text_splitter() -> RecursiveCharacterTextSplitter:
    return RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )


def load_documents(folder_path: str, patterns: Iterable[str]):
    all_documents = []

    for pattern in patterns:
        loader = DirectoryLoader(
            folder_path,
            glob=pattern,
            recursive=True,
            show_progress=True,
            silent_errors=True,
        )

        documents = loader.load()

        if not documents:
            print(f"No documents found for pattern: {pattern}")
            continue

        print(f"Loaded {len(documents)} documents for pattern: {pattern}")
        all_documents.extend(documents)

    return all_documents


def split_documents(documents, text_splitter):
    if not documents:
        return []

    return text_splitter.split_documents(documents)


def ingest_folder(
    folder_path: str,
    collection_name: str = "palestinian_cities",
    persist_directory: str = "chroma_db",
) -> Chroma:
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder_path}")

    vector_db = create_vector_db(
        collection_name=collection_name,
        persist_directory=persist_directory,
    )

    text_splitter = create_text_splitter()

    documents = load_documents(
        folder_path=str(folder),
        patterns=SUPPORTED_PATTERNS,
    )

    chunks = split_documents(documents, text_splitter)

    if not chunks:
        print("No chunks were created. Nothing was added to Chroma.")
        return vector_db

    vector_db.add_documents(chunks)

    print(f"Ingested {len(chunks)} chunks into collection: {collection_name}")

    return vector_db


def main():
    load_dotenv()

    ingest_folder(
        folder_path="palestinian_cities",
        collection_name="palestinian_cities",
        persist_directory="chroma_db",
    )


if __name__ == "__main__":
    main()