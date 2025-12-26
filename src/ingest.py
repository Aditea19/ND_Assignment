import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

DATA_PATH = "data"
DB_PATH = "vector_db"

def load_docs():
    docs = []
    for f in os.listdir(DATA_PATH):
        path = os.path.join(DATA_PATH, f)
        if f.endswith(".pdf"):
            loader = PyPDFLoader(path)
        else:
            loader = TextLoader(path)
        docs.extend(loader.load())
    return docs

def main():
    print("Loading documents...")
    docs = load_docs()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    print("Creating embeddings...")
    embedder = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    print("Saving to vector database...")
    Chroma.from_documents(
        documents=chunks,
        embedding=embedder,
        persist_directory=DB_PATH
    )

    print("Ingestion done!")

if __name__ == "__main__":
    main()
