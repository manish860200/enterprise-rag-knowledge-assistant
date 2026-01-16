import google.generativeai as genai
# Gemini SDK for generating answers

from config import GEMINI_API_KEY
# Import API key from config

genai.configure(api_key=GEMINI_API_KEY)
# Configure Gemini with API key
def answer_question(retriever, question):
    # Generate an answer using retrieved context and Gemini

    docs = retriever.get_relevant_documents(question)
    # Fetch top relevant chunks for the question

    context = "\n\n".join([doc.page_content for doc in docs])
    # Combine chunk texts into a single context
    model = genai.GenerativeModel("models/gemini-1.5-flash")
    # Initialize Gemini model

    prompt = f"""
    Answer the question using ONLY the context below.
    If the answer is not in the context, say "I don't know".

    Context:
    {context}

    Question:
    {question}
    """
    # RAG prompt to reduce hallucination

    response = model.generate_content(prompt)
    # Generate answer from Gemini

    return response.text
    # Return final answer
