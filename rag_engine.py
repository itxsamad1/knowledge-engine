import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import CTransformers

class RAGEngine:
    def __init__(self):
        # Force CPU for embeddings to avoid GPU compatibility issues
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'}
        )
        self.vector_store = None
        # Initialize LLM with Auto-Configuration
        config = {'max_new_tokens': 256, 'temperature': 0.5, 'context_length': 2048}
        
        # Check for CUDA (NVIDIA GPU)
        try:
            import torch
            if torch.cuda.is_available():
                print(f"🚀 CUDA Detected: {torch.cuda.get_device_name(0)}")
                config['gpu_layers'] = 50 # Offload all layers to GPU
            else:
                print("⚠️ CUDA not available, running on CPU")
        except ImportError:
             print("⚠️ Torch not found, running on CPU")

        # Try initializing with GPU config first
        try:
            print("Attempting to load model with GPU acceleration...")
            self.llm = CTransformers(
                model="models/tinyllama.gguf",
                model_type="llama",
                config=config
            )
        except Exception as e:
            print(f"⚠️ GPU Initialization failed: {e}")
            print("🔄 Falling back to CPU mode...")
            # Remove GPU-specific config
            if 'gpu_layers' in config:
                del config['gpu_layers']
            
            self.llm = CTransformers(
                model="models/tinyllama.gguf",
                model_type="llama",
                config=config
            )

    def ingest_documents(self, file_paths):
        """
        Loads PDFs and splits them into chunks.
        """
        documents = []
        for path in file_paths:
            loader = PyPDFLoader(path)
            documents.extend(loader.load())
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = text_splitter.split_documents(documents)
        return chunks

    def build_index(self, chunks):
        """
        Creates FAISS index from chunks.
        """
        self.vector_store = FAISS.from_documents(chunks, self.embeddings)
        return self.vector_store

    def query(self, query_text):
        """
        Retrieves relevant context and generates a response.
        """
        if not self.vector_store:
            return "Index not built. Please upload documents first."
        
        # Retrieve
        docs = self.vector_store.similarity_search(query_text, k=3)
        context = "\n".join([doc.page_content for doc in docs])
        
        # Generate
        prompt = f"Context: {context}\n\nQuestion: {query_text}\n\nAnswer:"
        response = self.llm.invoke(prompt)
        return response

if __name__ == "__main__":
    print("RAG Engine Initialized")
