# Congressional Bill RAG Assistant
A Retrieval Augmnented Generation (RAG) application that ingests congressional bill summaries from the Congress API, stores semantic embeddings in a FAISS vector database and generates responses using a local LLM model through Ollama.

## Overview
The system retrieves recent congressional bill summaries from the Congress API, converts them into vector embeddings, stores them in a FAISS vector database, and retrieves relevant context at query time before generating a response with a local LL.

This architecture allows the model to answer questions using current legislative data rather than relying solely on pretrained knowledge.


## Features
- Retrieves congressional bill summaries from the Congress API
- Parses and normalizes legislative data into LangChain Documents
- Chunks bill text for efficient retrieval
- Generates embeddings using HuggingFace Sentence Transformers
- Stores vectors locally using FAISS
- Performs semantic similarity search
- Generates answers usong a local Ollama-hosted LLM
- Maintains metadata for traceabiltiy and future filtering


## Architecture
User Query
->
Similarity Search (FAISS)
->
Relevant Bill Chunks Retrieved
->
Context + User Question
->
Local LLM (Ollama)
->
Generated Response


### Ingestion Pipeline
Congress API
->
JSON Response
->
Document Normalization
->
Chunking
->
Embeddings
->
FAISS Vector Store


## Tech Stack

### AI/Machine Learning
- LangChain
- HuggingFace Sentence Transformers
- FAISS
- Ollama
- Llama 3

### Backend
- Python
- Requests
- Python Dotenv

### Data Source
- Congress API




## How It Works
### 1. Data Ingestion
Recent Congressional bills are retrieved from the Congress API

Relevant fields are then extracted and converted into a LangChain Document Object

### 2. Chunking
Documents are split into smaller chunks to improve retrieval quality and embedding performance

### 3. Embedding Generation
Each chunk is converted into a vector representation usign a HuggingFace embedding model

### 4. Vector Storage
Embeddings are stored locally in a FAISS index for efficient similarity search

### 5. Retrieval
When a user submits a question, the query is embedding and compared against stored vectors to identify the most relevant bill summaries

### 6. Response Generation
Retrieved context is combined with the user query and passed to a local LLM through Ollama to generate a grounded response


## Future Improvements
- Metadata based filtering by chamber, sponsor, or policy area
- Hybrid Search (keyword + semantic retrieval)
- Automated Scheduled ingestion of new bills
- Web based UI
- Source citation generation
- Multi-agent retrieval and analysis workflows

