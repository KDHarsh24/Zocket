import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Initialize global vector store variable
vector_store = None

def initialize_rag():
    """
    Loads the marketing data, splits it, and initializes the vector store.
    This should be called on startup.
    """
    global vector_store
    
    # Check if API key is present (Only needed for LLM now, not Embeddings)
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not found. Agent generation will not work.")

    try:
        # 1. Load Data
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(current_dir, "data", "marketing_knowledge.txt")
        loader = TextLoader(file_path, encoding="utf-8")
        documents = loader.load()

        # 2. Split Text
        # Using RecursiveCharacterTextSplitter to better handle large blocks of text
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = text_splitter.split_documents(documents)

        # 3. Create Embeddings & Vector Store
        # Using HuggingFaceEmbeddings (local, free) to avoid OpenAI Quota limits for embeddings
        print("Loading local embedding model (this might take a moment)...")
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        vector_store = Chroma.from_documents(
            documents=chunks, 
            embedding=embeddings,
            collection_name="marketing_knowledge"
        )
        print("RAG System Initialized Successfully.")
        
    except Exception as e:
        print(f"Error initializing RAG: {e}")

def retrieve_context(query: str, k: int = 2):
    """
    Retrieves relevant documents for a given query.
    """
    global vector_store
    if not vector_store:
        return ["RAG System not initialized or API key missing."]
    
    results = vector_store.similarity_search(query, k=k)
    return [doc.page_content for doc in results]
