import os

from dotenv import load_dotenv

from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.vectorstores import Chroma

load_dotenv()

embedding = HuggingFaceEmbeddings(

    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(

    persist_directory="../vector_db",

    embedding_function=embedding
)

retriever = db.as_retriever(

    search_kwargs={

        "k": int(os.getenv("RETRIEVER_K"))
    }
)