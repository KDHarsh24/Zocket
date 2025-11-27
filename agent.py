import os
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from rag_engine import retrieve_context

def run_marketing_agent(query: str):
    """
    Runs the marketing research agent.
    1. Retrieves context from the knowledge base.
    2. Generates a response using the LLM (Gemini or OpenAI).
    """
    
    # Check for keys
    openai_key = os.getenv("OPENAI_API_KEY")
    google_key = os.getenv("GOOGLE_API_KEY")
    
    if not openai_key and not google_key:
        return {
            "response": "Error: No API keys found. Please set OPENAI_API_KEY or GOOGLE_API_KEY in your .env file.",
            "sources": []
        }

    # 1. Retrieve Context
    context_docs = retrieve_context(query)
    context_text = "\n\n".join(context_docs)

    # 2. Define the Prompt
    template = """You are an expert Marketing Researcher Agent. 
    Your goal is to help users with marketing insights, ad copy, and strategy.
    
    Use the following context retrieved from your knowledge base to answer the user's question.
    If the answer is not in the context, use your general knowledge but mention that it's general knowledge.
    
    Context:
    {context}
    
    User Question: 
    {question}
    
    Answer:"""
    
    prompt = ChatPromptTemplate.from_template(template)
    
    # 3. Initialize LLM
    # Prefer Google Gemini (Free Tier) if available, else OpenAI
    if google_key:
        print("Using Google Gemini (Free Tier)...")
        # Using gemini-2.0-flash as it is available in the user's model list
        llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.7)
    else:
        print("Using OpenAI GPT-4o Mini...")
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    
    # 4. Build Chain
    chain = (
        {"context": lambda x: context_text, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    # 5. Execute
    try:
        response = chain.invoke(query)
    except Exception as e:
        # Handle Quota errors for OpenAI
        if "insufficient_quota" in str(e) or "429" in str(e):
            print("OpenAI Quota Exceeded. Falling back to simple context result.")
            response = "Based on your query, here are the relevant insights from our knowledge base:\n\n"
            for doc in context_docs:
                response += f"{doc}\n\n"
        else:
            # If it's another error (like Gemini error), re-raise or handle
            print(f"Error during generation: {e}")
            response = f"Error generating response: {str(e)}"
            
    return {
        "response": response,
        "sources": context_docs
    }
