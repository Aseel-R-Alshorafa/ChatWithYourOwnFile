# 📄 Chat with Your Own Files (RAG App)

This project is a Retrieval-Augmented Generation (RAG) application built with:

- LangChain
- ChromaDB
- OpenAI (GPT-5 Nano)
- Streamlit

It allows users to:
1. Upload their own documents (.txt, .pdf, .docx)
2. Store them in a vector database
3. Ask questions and get answers based only on the uploaded content

---

## 🚀 Features

- File upload via Streamlit UI
- Automatic document ingestion & chunking
- Semantic search using embeddings
- Conversational chat with memory
- Fast responses using gpt-5-nano

---

## 🗂️ Project Structure

project/
│
├── ingestion_data.py   # Handles document ingestion
├── chat.py             # Handles RAG chain + memory
├── app.py              # Streamlit UI
├── chroma_db/          # Vector database
├── .env                # API keys
└── README.md

---

## ⚙️ Installation

```bash
git clone <your-repo-url>
cd project
pip install streamlit langchain langchain-openai langchain-chroma langchain-community python-dotenv pypdf docx2txt
```

---

## 🔑 Environment Variables

Create a .env file:

OPENAI_API_KEY=your_api_key_here

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. ingestion_data.py
   - Loads files
   - Splits into chunks
   - Stores embeddings in ChromaDB

2. chat.py
   - Retrieves relevant chunks
   - Sends them to the model
   - Maintains chat history

3. app.py
   - Upload file
   - Process it
   - Chat with it

---

## ⚠️ Notes

- The model answers only from provided context
- If not found, it returns:
  لا أعرف من خلال الملفات المتوفرة

- Default collection:
  palestinian_cities

---

## 🐛 Debugging

Check DB:

```python
print(vector_db._collection.count())
```

Check retrieval:

```python
docs = retriever.invoke("your question")
print(docs)
```

---

## 🔮 Improvements

- Add source citations
- Multi-user support
- Multiple file uploads
- Streaming responses

---

## 👨‍💻 Author

Built using LangChain + Streamlit
