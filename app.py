# Import document loader for testing
from rag.document_loader import load_documents

# Load documents from data folder
docs = load_documents("data")

# Print number of loaded documents
print(len(docs))

# Print first 200 characters of first document
print(docs[0].page_content[:200])
from rag.document_loader import load_documents
# Load raw documents

from rag.text_splitter import split_documents
# Split documents into chunks

from embeddings.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store
)
# Create, save, and load FAISS vector store

from rag.retriever import get_retriever
# Get top-k retriever

from rag.qa_chain import answer_question
# Ask questions using RAG + Gemini

# 1. Load raw documents
documents = load_documents("data")

# 2. Split documents into chunks
chunks = split_documents(documents)

# 3. Create vector store from chunks
vector_store = create_vector_store(chunks)

# 4. Create retriever (top-k search)
retriever = get_retriever(vector_store)

# 5. Ask a question
question = "What is this document about?"
answer = answer_question(retriever, question)

print(answer)
# Print final RAG answer

