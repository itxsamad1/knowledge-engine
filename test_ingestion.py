from rag_engine import RAGEngine
import os

def test_ingestion():
    engine = RAGEngine()
    file_path = "dummy.pdf"
    
    if not os.path.exists(file_path):
        print("Error: dummy.pdf not found")
        return

    print(f"Ingesting {file_path}...")
    chunks = engine.ingest_documents([file_path])
    
    print(f"Successfully created {len(chunks)} chunks.")
    if chunks:
        print(f"Sample chunk content: {chunks[0].page_content[:100]}...")

if __name__ == "__main__":
    test_ingestion()
