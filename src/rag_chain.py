from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import (
    GOOGLE_API_KEY,
    PREPROCESSING_MODEL,
    RESPONSE_MODEL,
    PREPROCESSING_PROMPT,
    SYSTEM_PROMPT,
    RESPONSE_PROMPT,
    RETRIEVAL_TOP_K,
)
from src.vectorstore import load_vectorstore


class RAGChain:
    def __init__(self):
        self.vectorstore = load_vectorstore()
        self.retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": RETRIEVAL_TOP_K}
        )

        self.preprocess_llm = ChatGoogleGenerativeAI(
            model=PREPROCESSING_MODEL, google_api_key=GOOGLE_API_KEY, temperature=0.1
        )

        self.response_llm = ChatGoogleGenerativeAI(
            model=RESPONSE_MODEL, google_api_key=GOOGLE_API_KEY, temperature=0.3
        )

    def preprocess_query(self, query):
        current_date = datetime.now().strftime("%B %d, %Y")

        prompt = PREPROCESSING_PROMPT.format(query=query, current_date=current_date)

        response = self.preprocess_llm.invoke(prompt)
        return response.content.strip()

    def get_context(self, query):
        docs = self.retriever.invoke(query)

        context_parts = []
        for doc in docs:
            source = doc.metadata.get("source_file", "Unknown")
            context_parts.append(f"[{source}]\n{doc.page_content}")

        return "\n\n---\n\n".join(context_parts)

    def generate_response(self, question, context):
        prompt = RESPONSE_PROMPT.format(context=context, question=question)

        messages = [("system", SYSTEM_PROMPT), ("human", prompt)]

        response = self.response_llm.invoke(messages)
        return response.content.strip()

    def query(self, user_input):
        cleaned_query = self.preprocess_query(user_input)

        context = self.get_context(cleaned_query)

        response = self.generate_response(cleaned_query, context)

        return {"original": user_input, "cleaned": cleaned_query, "response": response}
