from rag_engine import RAGEngine
import os

def test_embedding():
    engine = RAGEngine()
    file_path = "dummy.pdf"
    
    if not os.path.exists(file_path):
        print("Error: dummy.pdf not found")
        return

    print("Ingesting documents...")
    chunks = engine.ingest_documents([file_path])
    
    print("Building index...")
    vector_store = engine.build_index(chunks)
    
    print("Index built successfully!")
    print(f"Number of vectors: {vector_store.index.ntotal}")
    
    # Test retrieval
    query = "dummy"
    print(f"Testing retrieval for query: '{query}'")
    docs = vector_store.similarity_search(query, k=1)
    if docs:
        print(f"Retrieved: {docs[0].page_content[:50]}...")
    else:
        print("No documents retrieved.")

if __name__ == "__main__":
    test_embedding()
