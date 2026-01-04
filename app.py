import streamlit as st
import os
from rag_engine import RAGEngine

st.set_page_config(page_title="The Knowledge Engine", layout="wide")

st.title("🧠 The Knowledge Engine")
st.markdown("### Local RAG System powered by your Laptop")

# Initialize Session State
if "rag_engine" not in st.session_state:
    st.session_state.rag_engine = RAGEngine()
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar for File Upload
with st.sidebar:
    st.header("📂 Document Upload")
    uploaded_files = st.file_uploader("Upload PDFs", type=["pdf"], accept_multiple_files=True)
    
    if st.button("Process Documents"):
        if uploaded_files:
            with st.spinner("Processing... (This uses your 64GB RAM!)"):
                # Save uploaded files temporarily
                temp_dir = "temp_docs"
                os.makedirs(temp_dir, exist_ok=True)
                file_paths = []
                for file in uploaded_files:
                    path = os.path.join(temp_dir, file.name)
                    with open(path, "wb") as f:
                        f.write(file.getbuffer())
                    file_paths.append(path)
                
                # Ingest
                chunks = st.session_state.rag_engine.ingest_documents(file_paths)
                st.session_state.rag_engine.build_index(chunks)
                st.success(f"Processed {len(chunks)} chunks!")
        else:
            st.warning("Please upload files first.")

# Chat Interface
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about your documents..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.rag_engine.query(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
