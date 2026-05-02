from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from data_ingestion import create_vector_db

load_dotenv()

collection_name = "palestinian_cities"
persist_directory = "chroma_db"

vector_db = create_vector_db(collection_name, persist_directory)

print("Documents in Chroma:", vector_db._collection.count())

retriever = vector_db.as_retriever(search_kwargs={"k": 4})

chat_history_memory = ChatMessageHistory()

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def get_messages(_):
    return chat_history_memory.messages

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful assistant that answers questions only using the provided context.

If the answer is not in the context, say: لا أعرف من خلال الملفات المتوفرة.

Context:
{retrieved_context}"""
    ),
    ("placeholder", "{chat_history_messages}"),
    ("human", "{question}")
])

chatbot = ChatOpenAI(model_name="gpt-5-nano")

chain = {
    "retrieved_context": retriever | RunnableLambda(format_docs),
    "question": RunnablePassthrough(),
    "chat_history_messages": RunnableLambda(get_messages),
} | prompt | chatbot | StrOutputParser()

def execute_chain_with_memory(chain, question):
    answer = chain.invoke(question)

    chat_history_memory.add_user_message(question)
    chat_history_memory.add_ai_message(answer)

    print(f"Full chat message history: {chat_history_memory.messages}\n\n")
    return answer

# print(execute_chain_with_memory(chain, "اين تقع مدينةالخليل  ؟"))