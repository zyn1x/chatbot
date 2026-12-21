# Streamlit LangGraph Chatbot

A simple chat application built with Streamlit and LangGraph. The graph sends
messages to a Groq-hosted language model and keeps conversation state using a
LangGraph checkpointer.

## Requirements

- Python 3.10 or newer
- A Groq API key

## Setup

1. Clone the repository and change into its directory:

   ```bash
   git clone https://github.com/zyn1x/chatbot.git
   cd chatbot
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, activate it with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the application dependencies:

   ```bash
   python -m pip install streamlit langgraph langchain-core langchain-groq python-dotenv
   ```

4. Create a `.env` file in the repository root and add your Groq API key:

   ```dotenv
   GROQ_API_KEY=your_groq_api_key
   ```

   `langgraph_backend.py` loads this file with `python-dotenv`. Keep the key
   private and do not commit `.env`.

## Run

From the repository root, with the virtual environment activated, start the
Streamlit app:

```bash
streamlit run streamlit_frontend.py
```

Open the local URL printed by Streamlit (usually
`http://localhost:8501`) in your browser.

## Conversation memory

The graph uses LangGraph's `InMemorySaver` checkpointer and the frontend passes
a `thread_id` of `"1"` when invoking it. The graph can therefore retain message
state for that thread while the app process is running. This checkpointer stores
state in RAM only: conversations are lost when the process stops or restarts,
and are not stored in a database or shared across separate app processes.

For durable conversation history, replace `InMemorySaver` with a persistent
LangGraph checkpointer (for example, a SQLite or PostgreSQL checkpointer), and
use a distinct thread ID for each conversation.

## Project files

- `streamlit_frontend.py` — Streamlit chat interface.
- `langgraph_backend.py` — LangGraph workflow, Groq model, and in-memory
  checkpointer.
