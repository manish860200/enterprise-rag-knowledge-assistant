from langchain_community.vectorstores import FAISS
# FAISS is used to store and search embeddings efficiently

from langchain_google_genai import GoogleGenerativeAIEmbeddings
# Gemini embeddings convert text chunks into vectors

import os
# os is used for saving and loading the vector database
def create_vector_store(chunks):
    # Create a FAISS vector store from document chunks

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001"
    )
    # Initialize Gemini embedding model
    vector_store = FAISS.from_documents(
    chunks,
    embeddings
    )
    # Convert chunks into embeddings and store in FAISS
    return vector_store
    # Return vector store for retrieval
def save_vector_store(vector_store, path="faiss_index"):
    # Save FAISS index to disk so it can be reused later
    vector_store.save_local(path)


def load_vector_store(path="faiss_index"):
    # Load FAISS index from disk instead of rebuilding
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001"
    )
    # Embeddings are required again to load FAISS correctly

    return FAISS.load_local(path, embeddings)
    # Return loaded vector store
