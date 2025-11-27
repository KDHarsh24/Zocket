# Technical Write-up: Answers to Assignment Questions

## 1. Use of Graph RAG / Agentic RAG

**Current Implementation vs. Proposed Agentic Approach:**
While our current prototype utilizes a standard Retrieval Augmented Generation (RAG) pipeline (Retrieve $\rightarrow$ Generate), upgrading to an **Agentic RAG** architecture using tools like **LangGraph** would significantly enhance the system's reasoning capabilities.

**How it helps:**
*   **Multi-step Reasoning:** A standard RAG retrieves context once. An Agentic RAG can break a complex query like *"Research competitor strategies for summer sales and write 3 ad variations"* into a directed acyclic graph (DAG) of tasks:
    1.  *Planner Node:* Decompose the request.
    2.  *Researcher Node:* Query the vector DB specifically for "competitor strategies".
    3.  *Copywriter Node:* Use the research output to generate ad variations.
    4.  *Reviewer Node:* Check if the ads match the "summer" theme.
*   **Improved Precision:** By isolating the retrieval context for each specific sub-task, we reduce "noise" in the context window, ensuring the LLM focuses only on relevant data for the current step.

## 2. Knowledge Graph Integration

**Structuring Domain Knowledge:**
A vector database captures *semantic similarity*, but a **Knowledge Graph (KG)** captures *structured relationships*. For a marketing agent, we could model the domain as follows:
*   **Entities:** `Platform` (Facebook, LinkedIn), `Goal` (Brand Awareness, Lead Gen), `Tone` (Urgent, Professional), `Audience` (B2B, Gen Z).
*   **Relationships:** `(Facebook) --[PRIORITIZES]--> (Visual Creative)`, `(Summer Sale) --[REQUIRES]--> (Urgency)`, `(B2B) --[PREFERS]--> (Whitepapers)`.

**Example of Improved Relevance:**
If a user asks: *"How do I increase leads on LinkedIn?"*
*   **Vector Search** might just find generic articles containing "leads" and "LinkedIn".
*   **Knowledge Graph** traversal could follow the path: `LinkedIn` $\rightarrow$ `Audience: Professionals` $\rightarrow$ `Content Type: Case Studies`.

## 3. Evaluation Strategy

To ensure the agent provides accurate and safe marketing advice, I would implement a hybrid evaluation strategy:

**Automated Testing (Ragas / DeepEval):**
We would use the **Ragas** framework to calculate the following metrics on a test set of 50+ Golden Q&A pairs:
*   **Faithfulness:** Measures if the generated answer is derived *solely* from the retrieved context (crucial to prevent hallucinating fake marketing statistics).
*   **Answer Relevance:** Measures how pertinent the answer is to the user's prompt.
*   **Context Precision:** Measures if the relevant documents were ranked at the top of the retrieval list.

**Manual / Human-in-the-Loop:**
*   **Red Teaming:** Manually testing the agent with adversarial queries (e.g., "Write a misleading ad") to ensure safety guardrails are working.
*   **Subject Matter Expert (SME) Review:** A marketing expert reviews a random sample of 10% of logs weekly to grade the "creativity" of the ad copy, which is hard to measure automatically.

## 4. Pattern Recognition and Improvement Loop

The agent can evolve from a static system to a learning system through the following mechanisms:

**1. Explicit Feedback Loop (RLHF):**
*   Embed "Thumbs Up / Thumbs Down" buttons in the UI.
*   **Positive Feedback:** The Query + Answer pair is saved to a "Few-Shot Example" database. Future prompts will dynamically include these high-quality examples to guide the LLM.
*   **Negative Feedback:** Flagged for review. These queries are added to the evaluation dataset to ensure the next model update fixes them.

**2. Semantic Memory (Long-term Adaptation):**
*   Using **LangGraph's Checkpointer** or a separate memory vector store, the agent can remember user-specific preferences (e.g., *"This user always prefers a 'Witty' tone"*).
*   Over time, the agent implicitly adjusts its default style for that specific user without needing explicit instructions in every prompt.

## 5. Additional Improvements: Vector Database Upgrade

**Scalability & Performance:**
*   **Migration to Production-Grade DB:** Moving from the local ChromaDB instance to a managed solution like **Pinecone**, **Weaviate**, or **Qdrant**.
*   **Benefits:**
    *   **Hybrid Search:** Combining dense vector search (semantic) with sparse keyword search (BM25) to improve retrieval accuracy for specific marketing terms.
    *   **Scalability:** Handling millions of marketing blog chunks with low latency (<50ms).
    *   **Metadata Filtering:** Efficiently filtering search results by date (e.g., "only strategies from 2025") or source authority.
