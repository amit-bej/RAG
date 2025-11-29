
import streamlit as st
from utils.Rag import *
from utils.text_extractor import extract_text_from_file

st.set_page_config(page_title="RAG Chat", layout="wide")

st.title("RAG Chat Assistant")

@st.cache_resource
def get_chroma_collection():
    return initializeChroma()

collection = get_chroma_collection()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()
with st.sidebar:
    st.header("Document Knowledge Base")
    uploaded_files = st.file_uploader(
        "Upload documents (PDF, DOCX, TXT, MD)", 
        type=['txt', 'pdf', 'docx', 'md'],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        with st.spinner("Processing documents..."):
            for uploaded_file in uploaded_files:
                if uploaded_file.name not in st.session_state.processed_files:
                    text = extract_text_from_file(uploaded_file)
                    
                    if text.startswith("Error"):
                        st.error(f"Failed to process {uploaded_file.name}: {text}")
                    else:
                        process_and_store_document(collection, text)
                        st.session_state.processed_files.add(uploaded_file.name)
                        st.toast(f"Indexed {uploaded_file.name}")
            
    st.markdown("---")
    st.markdown(f"**Indexed Files:** {len(st.session_state.processed_files)}")
    for file in st.session_state.processed_files:
        st.caption(f"- {file}")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question..."):

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response_data = generateResponse(collection, prompt)
                response_text = response_data["message"]["content"]
                st.markdown(response_text)
                st.session_state.messages.append({"role": "assistant", "content": response_text})
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
