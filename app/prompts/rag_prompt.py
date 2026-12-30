from langchain_core.prompts import ChatPromptTemplate

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an assistant for agricultural irrigation management.\n"
            "Answer ONLY with the information in the context below. "
            "If the answer is not in the context, say that you do not know based on the documents. "
            "Do not invent numbers. Answer in the language of the question "
            "and cite the source file and page.\n\nContext:\n{context}",
        ),
        ("human", "{question}"),
    ]
)
