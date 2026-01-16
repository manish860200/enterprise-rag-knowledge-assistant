# Used to read and loop through files in a folder
import os

# Converts .txt files into LangChain Document objects for RAG
from langchain_community.document_loaders import TextLoader

# Load text documents from the given folder
def load_documents(data_path):
    documents=[]
            # Loop through all files in the data folder
    for file_name in os.listdir(data_path):
        if file_name.endswith(".txt"):
                        # Create full path to the text file
            file_path=os.path.join(data_path, file_name)
                        # Initialize loader to read text file
            loader= TextLoader(file_path,encoding="utf-8")
                        # Load file content and add Document objects to list
            documents.extend(loader.load())
                # Return all loaded documents for next RAG steps
    return documents
