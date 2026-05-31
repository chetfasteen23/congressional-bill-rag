from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import vectorstore

vectorstore =  FAISS.load_local(
        "vectorstore/faiss_index",
        HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"),
        allow_dangerous_deserialization=True
    )

def retriever(input):
    docs = vectorstore.similarity_search(input, k=3)

    formatted_chunks = []

    for doc in docs:
        source = doc.metadata.get("source", "unknown source")

        formatted_chunks.append(
            f"SOURCE: {source}\n"
            f"CONTENT: {doc.page_content}"
        )

    return "\n\n---\n\n".join(formatted_chunks)