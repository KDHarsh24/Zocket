# Marketing Research Agent

This is a prototype AI agent designed to assist with marketing research tasks. It uses a Retrieval Augmented Generation (RAG) approach to answer user queries based on a knowledge base of marketing best practices.

## Project Structure

- `app.py`: FastAPI application serving the agent.
- `agent.py`: Logic for the AI agent (LangChain + OpenAI).
- `rag_engine.py`: Handles vector database (ChromaDB) and document retrieval.
- `data/`: Contains the knowledge base (text files).

## Setup & Run

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set Environment Variables:**
    Create a `.env` file in this directory.
    
    **Option A: OpenAI (Paid)**
    ```
    OPENAI_API_KEY=sk-your-api-key-here
    ```
    
    **Option B: Google Gemini (Free Tier)**
    If you don't have OpenAI credits, you can use Google's Gemini Pro for free.
    [Get a free API Key here](https://aistudio.google.com/app/apikey).
    ```
    GOOGLE_API_KEY=your-google-api-key-here
    ```

3.  **Run the Server:**
    ```bash
    python app.py
    ```
    The API will start at `http://localhost:8000`.

4.  **Test the Agent:**
    You can use the Swagger UI at `http://localhost:8000/docs` or send a POST request:
    ```bash
    curl -X POST "http://localhost:8000/run-agent" -H "Content-Type: application/json" -d "{\"query\": \"How do I write good ad copy for a summer sale?\"}"
    ```

---

## Technical Write-up

### Architecture and Tools
This solution is built using a **FastAPI** backend to ensure a lightweight and high-performance interface. The core logic utilizes **LangChain** for orchestrating the LLM interactions and **ChromaDB** as a local vector store for the RAG (Retrieval Augmented Generation) system.
- **LLM:** OpenAI's GPT-3.5-turbo is used for reasoning and answer synthesis. (Includes a fallback mode if API quota is exceeded).
- **RAG:** We ingest marketing knowledge from text files, chunk them, and embed them using **HuggingFace Embeddings** (local model). When a user queries the agent, relevant chunks are retrieved to ground the model's response.

### Challenges Faced
- **API Quota Limits:** During development, we encountered OpenAI API quota limits. To solve this, we switched the embedding model to a local HuggingFace model (`all-MiniLM-L6-v2`) to save costs and implemented a graceful fallback mechanism that returns the raw retrieved context if the LLM generation fails.
- **Context Relevance:** Ensuring the retrieved documents were actually relevant to the specific nuance of a marketing query (e.g., distinguishing between "ad copy" and "strategy"). This was mitigated by using a semantic search (vector embeddings) rather than keyword matching.
- **State Management:** For a simple prototype, the agent is stateless. However, maintaining conversation history for follow-up questions would be a challenge in a production environment.

### Potential Improvements & Next Steps
1.  **Graph RAG / Knowledge Graph:** Currently, the system uses flat vector search. Integrating a Knowledge Graph (e.g., Neo4j) would allow the agent to understand relationships between concepts (e.g., `Summer Sale` -> `Urgency` -> `CTA`). This would improve reasoning for complex queries like "What is the best psychological trigger for a B2B summer campaign?".
2.  **Agentic Behavior:** We could upgrade the agent to use **LangGraph**. This would allow it to break down complex tasks (e.g., "Research competitors and write 3 ad variations") into sub-steps: Search -> Analyze -> Draft -> Refine.
3.  **Evaluation:** Implementing an automated evaluation pipeline using **Ragas** or **DeepEval** to measure "faithfulness" (did it stick to the context?) and "answer relevancy".
