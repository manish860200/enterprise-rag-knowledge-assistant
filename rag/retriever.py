def get_retriever(vector_store, k=3):
    # Create a retriever to fetch top-k relevant chunks

    retriever = vector_store.as_retriever(
        search_kwargs={"k": k}
    )
    # Convert FAISS vector store into a retriever

    return retriever
    # Return retriever for query-time search
