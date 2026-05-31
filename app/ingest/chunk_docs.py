from langchain_text_splitters import RecursiveCharacterTextSplitter

def text_splitter(document):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return splitter.split_documents(document)