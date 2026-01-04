from rag_engine import RAGEngine
import os

def test_rag():
    engine = RAGEngine()
    file_path = "dummy.pdf"
    
    if not os.path.exists(file_path):
        print("Error: dummy.pdf not found")
        return

    print("Ingesting documents...")
    chunks = engine.ingest_documents([file_path])
    
    print("Building index...")
    engine.build_index(chunks)
    
    print("Testing RAG Query...")
    query = "What is this document about?"
    print(f"Question: {query}")
    
    response = engine.query(query)
    print(f"Answer: {response}")

if __name__ == "__main__":
    test_rag()
