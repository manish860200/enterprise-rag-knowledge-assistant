from langchain_text_splitters import RecursiveCharacterTextSplitter
# Correct import for newer LangChain versions
# Used to split long text into smaller overlapping chunks for RAG

def split_documents(documents):
    # Split documents into chunks for better retrieval
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,   # Size of each chunk
        chunk_overlap=200  # Overlap to keep context between chunks
    )
    chunks = splitter.split_documents(documents)
    # Split documents into overlapping chunks

    return chunks
    # Return chunks for embedding step
