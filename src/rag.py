from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from transformers import pipeline
from prompts import FINAL_PROMPT

DB_PATH = "vector_db"

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-large",
    max_new_tokens=200
)

def ask(question):
    embedder = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = Chroma(persist_directory=DB_PATH, embedding_function=embedder)
    retriever = db.as_retriever(search_kwargs={"k": 3})

    docs = retriever.invoke(question)
    if not docs:
        return "The provided documents do not contain this information."

    context = "\n\n".join(d.page_content for d in docs)
    prompt = FINAL_PROMPT.format(context=context, question=question)

    return generator(prompt)[0]["generated_text"]

if __name__ == "__main__":
    while True:
        q = input("\nAsk a policy question (type exit to quit): ")
        if q.lower() == "exit":
            break
        print("\n", ask(q))
