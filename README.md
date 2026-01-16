# Enterprise RAG Knowledge Assistant

## Description
A Retrieval-Augmented Generation (RAG) system that answers questions using enterprise documents.

## Features
- Document loading (TXT)
- Text chunking with overlap
- FAISS vector store
- Top-K retrieval
- Gemini-based answer generation

## Tech Stack
- Python
- LangChain
- FAISS
- Gemini API

## How it works
1. Load documents
2. Split into chunks
3. Embed and store vectors
4. Retrieve relevant context
5. Generate grounded answers

## Note
Local embeddings can be used for free development.
