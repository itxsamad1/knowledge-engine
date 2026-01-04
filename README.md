# 🧠 The Knowledge Engine

A local, privacy-focused Retrieval-Augmented Generation (RAG) system that runs entirely on your computer. Upload your PDF documents and chat with them using AI - no data leaves your machine!

![Knowledge Engine Demo](https://img.shields.io/badge/Status-Working-brightgreen) ![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **🔒 100% Local & Private**: All processing happens on your computer
- **📄 PDF Support**: Upload and analyze multiple PDF documents
- **💬 Interactive Chat**: Ask questions about your documents in natural language
- **🚀 Hardware Auto-Detection**: Automatically adapts to your system (CPU/GPU)
- **⚡ Fast Response**: Uses TinyLlama model for quick inference
- **🎨 Modern UI**: Clean Streamlit interface

## 🏗️ How It Works

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Upload    │─────▶│   Process    │─────▶│   Store in  │
│   PDFs      │      │  & Chunk     │      │   Vector DB │
└─────────────┘      └──────────────┘      └─────────────┘
                                                   │
                                                   ▼
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Display   │◀─────│  LLM Answers │◀─────│   Retrieve  │
│   Answer    │      │   Question   │      │   Context   │
└─────────────┘      └──────────────┘      └─────────────┘
```

1. **Document Ingestion**: PDFs are loaded and split into chunks
2. **Embedding**: Each chunk is converted to a vector using `sentence-transformers`
3. **Storage**: Vectors are stored in a FAISS index
4. **Query**: Your question finds the most relevant chunks
5. **Generation**: TinyLlama generates an answer based on the context

## 📋 Prerequisites

- **Python**: 3.11 or 3.12 (⚠️ **NOT** 3.14 - AI libraries don't support it yet)
- **RAM**: Minimum 8GB (16GB+ recommended)
- **Storage**: ~2GB for dependencies + your documents
- **GPU (Optional)**: NVIDIA GPU with CUDA support for faster inference

## 🚀 Quick Start

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/itxsamad1/knowledge-engine.git
cd knowledge-engine
```

### 2️⃣ Check Your Python Version

```powershell
python --version
```

**If you see Python 3.14 or anything other than 3.11/3.12:**

```powershell
# Install Python 3.12
winget install Python.Python.3.12

# Restart your terminal after installation
```

### 3️⃣ Install Dependencies

**Standard Installation (CPU Mode):**

```powershell
py -3.12 -m pip install -r requirements.txt
```

**GPU Installation (Advanced - See GPU Notes Below):**

Currently, the project auto-falls back to CPU mode due to cutting-edge GPU compatibility issues. See [GPU Support](#-gpu-support) section.

### 4️⃣ Download the Model

Download the TinyLlama model file:
- **Model**: `tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf`
- **Source**: [Hugging Face - TinyLlama](https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF)

Place the model file in the `models/` folder and rename it to `tinyllama.gguf`:

```
knowledge_engine/
├── models/
│   └── tinyllama.gguf  ← Put the model here
├── app.py
├── rag_engine.py
└── ...
```

### 5️⃣ Run the App

**Option A: Using the Batch File (Windows)**

```powershell
.\run_app.bat
```

**Option B: Direct Command**

```powershell
py -3.12 -m streamlit run app.py
```

### 6️⃣ Access the Interface

Open your browser and navigate to:
```
http://localhost:8501
```

## 📖 Usage

1. **Upload Documents**: Click "Browse files" in the sidebar and select your PDFs
2. **Process**: Click "Process Documents" and wait for indexing to complete
3. **Ask Questions**: Type your question in the chat input at the bottom
4. **Get Answers**: The AI will respond based on the content of your documents

## 🔧 Troubleshooting

### "pip is not recognized"

This means Python isn't in your system PATH. Use `py -3.12 -m pip` instead:

```powershell
py -3.12 -m pip install -r requirements.txt
```

### "No module named 'streamlit'" or similar

Reinstall dependencies explicitly:

```powershell
py -3.12 -m pip install streamlit langchain langchain-community sentence-transformers faiss-cpu pypdf ctransformers langchain-huggingface
```

### App Crashes with CUDA Errors

The app automatically falls back to CPU mode if GPU initialization fails. This is normal on:
- Very new GPUs (like RTX 5060 Ti)
- Systems without CUDA installed
- Laptops with integrated graphics

The CPU mode works perfectly, just slightly slower.

### Model File Not Found

Ensure you've downloaded the model and placed it at:
```
knowledge_engine/models/tinyllama.gguf
```

## 🎮 GPU Support

### Current Status

The project **automatically detects** your hardware and **attempts GPU acceleration** but gracefully falls back to CPU if:
- Your GPU is too new (e.g., RTX 5060 Ti with CUDA sm_120)
- PyTorch doesn't have compatible binaries
- CUDA libraries are missing

### For Future GPU Support

When AI libraries catch up with newer GPUs, you can try:

```powershell
# Uninstall CPU version of PyTorch
py -3.12 -m pip uninstall torch

# Install GPU version (check pytorch.org for your CUDA version)
py -3.12 -m pip install torch --index-url https://download.pytorch.org/whl/cu124
```

## 📂 Project Structure

```
knowledge_engine/
├── models/              # LLM model storage
│   └── tinyllama.gguf
├── temp_docs/           # Temporarily uploaded PDFs (auto-created)
├── app.py               # Streamlit UI
├── rag_engine.py        # RAG logic (embeddings, retrieval, generation)
├── requirements.txt     # Python dependencies
├── run_app.bat          # Windows launcher script
├── .gitignore           # Git ignore rules
└── README.md            # You are here!
```

## 🛠️ Technology Stack

- **UI**: [Streamlit](https://streamlit.io/)
- **LLM**: [TinyLlama](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) via [CTransformers](https://github.com/marella/ctransformers)
- **Embeddings**: [sentence-transformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`)
- **Vector Store**: [FAISS](https://github.com/facebookresearch/faiss)
- **Framework**: [LangChain](https://www.langchain.com/)
- **PDF Processing**: [pypdf](https://github.com/py-pdf/pypdf)

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📝 License

This project is open-source and available under the MIT License.

## ⚠️ Important Notes

1. **Python Version**: Must be 3.11 or 3.12 (not 3.14+)
2. **First Run**: Will be slow due to downloading embedding models (~100MB)
3. **Privacy**: Everything runs locally - your documents never leave your machine
4. **Model Size**: TinyLlama is small but capable. For better answers, consider upgrading to larger models
5. **GPU Support**: Currently runs in CPU mode by default due to compatibility

## 🆘 Need Help?

If you encounter issues:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Ensure you're using Python 3.11 or 3.12
3. Verify the model file is in the correct location
4. Open an issue on GitHub with:
   - Your Python version (`python --version`)
   - Error message
   - Operating system

---

**Made with ❤️ for privacy-conscious AI enthusiasts**
