# RAG Chat Assistant

A local Retrieval-Augmented Generation (RAG) chat application built with Streamlit, Ollama, and ChromaDB. This tool allows you to upload documents and chat with them using a local LLM.

## Features

*   **Document Ingestion**: Upload multiple documents in PDF, DOCX, TXT, or MD formats.
*   **Local Processing**: All processing, including embedding and LLM inference, happens locally using Ollama and ChromaDB.
*   **Interactive Chat**: Chat interface to query your documents.
*   **Persistent Storage**: Uses ChromaDB for storing document embeddings.

## Prerequisites

*   **Python 3.10+**
*   **Ollama**: You need to have [Ollama](https://ollama.com/) installed and running.
    *   Make sure to pull the model you intend to use (e.g., `ollama pull llama3` or `mistral`).

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Linux/Mac
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Ensure Ollama is running.**

2.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```

3.  **Interact with the app:**
    *   Open your browser at the URL provided (usually `http://localhost:8501`).
    *   Upload your documents using the sidebar.
    *   Wait for the "Indexed" notification.
    *   Start chatting with your documents!

## Project Structure

*   `app.py`: Main Streamlit application.
*   `utils/`: Helper functions for RAG pipeline and text extraction.
*   `requirements.txt`: Python dependencies.
