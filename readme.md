
# 🤖 Local RAG System using Llama 3.2, Ollama, LangChain & ChromaDB

![Python](https://img.shields.io/badge/Python-3.14-blue)
![LangChain](https://img.shields.io/badge/LangChain-1.x-green)
![Ollama](https://img.shields.io/badge/Ollama-Llama%203.2-black)
![HuggingFace](https://img.shields.io/badge/Hugging%20Face-Embeddings-yellow)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-purple)

A **Retrieval-Augmented Generation (RAG)** application built using Llama 3.2, Ollama, LangChain, Hugging Face Embeddings, and ChromaDB.

This project allows users to ask questions about custom documents and receive relevant, context-aware answers using a locally running Large Language Model (LLM).

---

## 📌 Project Overview

Retrieval-Augmented Generation (RAG) combines information retrieval with generative AI.

Instead of relying only on the knowledge stored in an LLM, RAG retrieves relevant information from a custom knowledge base and provides that information to the LLM to generate more relevant responses.

This project implements a complete RAG pipeline using locally executed Llama 3.2.

### 🎯 Project Objectives

- Understand the working principles of RAG.
- Load different types of documents.
- Convert documents into smaller text chunks.
- Generate embeddings using Hugging Face.
- Store embeddings in ChromaDB.
- Retrieve relevant documents using similarity search.
- Generate answers using Llama 3.2 through Ollama.
- Build a locally running question-answering system.

---

## 🏗️ System Architecture

The following diagram illustrates the complete RAG architecture.

```mermaid
flowchart TD
    A["📄 Input Document"] --> B["Text Splitter"]
    B --> C["Text Chunks"]
    C --> D["Hugging Face Embeddings"]
    D --> E["Vector Embeddings"]
    E --> F[("ChromaDB Vector Database")]

    G["👤 User Question"] --> H["Similarity Search"]
    F --> H
    H --> I["Relevant Document Chunks"]
    I --> J["LangChain RetrievalQA"]
    G --> J
    J --> K["Llama 3.2 via Ollama"]
    K --> L["💬 Generated Answer"]

    style A fill:#dbeafe,stroke:#2563eb,color:#111827
    style F fill:#dcfce7,stroke:#16a34a,color:#111827
    style K fill:#fef3c7,stroke:#d97706,color:#111827
    style L fill:#d1fae5,stroke:#059669,color:#111827
```

### Architecture Explanation

1. **Document Loading:** Loads the input document containing information.
2. **Text Splitting:** Divides the document into smaller chunks.
3. **Embedding Generation:** Hugging Face converts text chunks into numerical vectors.
4. **Vector Storage:** ChromaDB stores the generated embeddings.
5. **User Query:** The user submits a question.
6. **Similarity Search:** ChromaDB retrieves the most relevant document chunks.
7. **RetrievalQA:** LangChain passes the retrieved context to the LLM.
8. **Answer Generation:** Llama 3.2 generates the final answer using retrieved context.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| LangChain | RAG framework |
| LangChain Core | Prompts, messages and runnable components |
| LangChain Community | Document loaders |
| LangChain Classic | Legacy chains such as RetrievalQA |
| LangChain Ollama | Ollama model integration |
| LangChain Hugging Face | Hugging Face embedding integration |
| LangChain Chroma | Chroma vector database integration |
| LangChain Text Splitters | Document splitting |
| Llama 3.2 | Large Language Model |
| Ollama | Local LLM execution |
| Hugging Face | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Sentence Transformers | Embedding generation |

---

## 📂 Project Structure

```text
RAG/
│
├── main.py
├── chroma_db/
│   └── Vector database files
├── README.md
├── requirements.txt
├── .env
└── .gitignore
```

---

## ⚙️ Installation and Setup

Follow these steps to set up the complete RAG project on your local machine.

### 🗺️ Installation Workflow

```mermaid
flowchart TD
    A["🐍 Install Python"] --> B["📁 Clone GitHub Repository"]
    B --> C["Create Virtual Environment"]
    C --> D["Install LangChain Packages"]
    D --> E["Install Document Loaders & Splitters"]
    E --> F["Install ChromaDB & Hugging Face"]
    F --> G["⚙️ Install Ollama"]
    G --> H["Download Llama 3.2"]
    H --> I["Load Hugging Face Embedding Model"]
    I --> J["Run main.py"]
    J --> K["📄 Load Documents"]
    K --> L["Generate Embeddings"]
    L --> M["Store Vectors in ChromaDB"]
    M --> N["💬 Ask Questions"]
    N --> O["Retrieve Relevant Context"]
    O --> P["Generate Answer using Llama 3.2"]

    style A fill:#dbeafe,stroke:#2563eb,color:#111827
    style G fill:#fef3c7,stroke:#d97706,color:#111827
    style M fill:#dcfce7,stroke:#16a34a,color:#111827
    style P fill:#d1fae5,stroke:#059669,color:#111827
```

### 1. Clone the Repository

```bash
git clone https://github.com/bibekpandey0521/RAG.git
cd RAG
```

### 2. Install Python

Download Python:

https://www.python.org/downloads/

Check the installed Python version:

```bash
python --version
```

This project was developed using Python 3.14.

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install LangChain Packages

Install the main LangChain packages:

```bash
python -m pip install -U langchain langchain-core langchain-classic langchain-community
```

Install model integrations:

```bash
python -m pip install -U langchain-ollama langchain-huggingface
```

Install ChromaDB and text processing packages:

```bash
python -m pip install -U langchain-chroma langchain-text-splitters chromadb sentence-transformers
```

Install document loader dependencies:

```bash
python -m pip install -U pypdf beautifulsoup4 pymupdf4llm
```

Install additional utilities:

```bash
python -m pip install -U python-dotenv
```

Optional Anthropic integration:

```bash
python -m pip install -U langchain-anthropic
```

### 5. Install Everything Using requirements.txt

Create a `requirements.txt` file:

```text
langchain
langchain-core
langchain-classic
langchain-community
langchain-ollama
langchain-huggingface
langchain-chroma
langchain-text-splitters
chromadb
sentence-transformers
pypdf
beautifulsoup4
pymupdf4llm
python-dotenv
```

Install all dependencies:

```bash
python -m pip install -r requirements.txt
```

Optional Anthropic integration:

```bash
python -m pip install langchain-anthropic
```

### 6. Verify LangChain Installation

```bash
python -m pip list | findstr langchain
```

Check individual packages:

```bash
python -m pip show langchain
python -m pip show langchain-core
python -m pip show langchain-classic
python -m pip show langchain-community
python -m pip show langchain-ollama
python -m pip show langchain-huggingface
python -m pip show langchain-chroma
python -m pip show langchain-text-splitters
```

### 7. Install Ollama

Download and install Ollama:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

### 8. Download Llama 3.2

```bash
ollama pull llama3.2
```

Check installed models:

```bash
ollama list
```

Expected model:

```text
NAME
llama3.2:latest
```

Test the model:

```bash
ollama run llama3.2
```

### 9. Configure Hugging Face Embeddings

Embedding model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Install:

```bash
python -m pip install -U langchain-huggingface sentence-transformers
```

Example:

```python
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

The model downloads automatically when initialized for the first time.

### 10. Configure Environment Variables (Optional)

If you want to use Anthropic Claude, create a `.env` file:

```env
ANTHROPIC_API_KEY=your_anthropic_api_key
```

Load the API key:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
```

Note: Anthropic is optional. The main RAG project uses Ollama and does not require an Anthropic API key.

### 11. Run the Project

Make sure Ollama is running and the Llama model is available.

```bash
python main.py
```

The application will:

- Load the input document.
- Split the document into chunks.
- Generate embeddings using Hugging Face.
- Store vectors in ChromaDB.
- Retrieve relevant information.
- Generate answers using Llama 3.2 through Ollama.

---

## 🧠 Models Used

### 1. Llama 3.2

Llama 3.2 is used as the Large Language Model (LLM).

**Purpose:**

- Understand user questions.
- Process retrieved document context.
- Generate natural language answers.
- Run locally using Ollama.

Model:

```text
llama3.2:latest
```

Initialize using LangChain:

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:latest",
    temperature=0.7
)
```

### 2. Hugging Face Embedding Model

Model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

**Purpose:**

- Convert text into numerical vector representations.
- Identify semantically similar documents.
- Support efficient similarity searching.

Initialize using LangChain:

```python
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

---

## 📄 Document Loading

LangChain Community provides different document loaders for extracting information from various file formats.

| Document Type | Loader | Import |
|---|---|---|
| PDF | PyPDFLoader | `langchain_community.document_loaders` |
| CSV | CSVLoader | `langchain_community.document_loaders` |
| HTML | BSHTMLLoader | `langchain_community.document_loaders` |
| Text | TextLoader | `langchain_community.document_loaders` |
| Website | WebBaseLoader | `langchain_community.document_loaders` |

### PDF Loader

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("Docker.pdf")

pages = loader.load()

print(pages[0].page_content)
```

### CSV Loader

```python
from langchain_community.document_loaders import CSVLoader

loader = CSVLoader("data.csv")

documents = loader.load()

print(documents[0].page_content)
```

### HTML Loader

```python
from langchain_community.document_loaders import BSHTMLLoader

loader = BSHTMLLoader("test.html")

documents = loader.load()

print(documents[0].page_content)
```

### PyMuPDF4LLM

PyMuPDF4LLM can also be used for extracting PDF content in a layout-aware format.

Install:

```bash
python -m pip install pymupdf4llm
```

Example:

```python
import pymupdf4llm

md_text = pymupdf4llm.to_markdown("Docker.pdf")

print(md_text)
```

---

## 🔄 RAG Workflow

The application follows two major stages.

### Stage 1: Document Indexing

1. Load the document.
2. Split the document into smaller chunks.
3. Generate embeddings for each chunk.
4. Store embeddings in ChromaDB.

### Stage 2: Retrieval and Generation

1. Accept a user question.
2. Search for relevant document chunks.
3. Retrieve the most relevant context.
4. Pass the context to Llama 3.2.
5. Generate the final answer.

---

## 💬 Example Questions

The RAG system can answer questions such as:

1. What is reinforcement learning and how does it work?
2. What are the main applications of computer vision?
3. How is NLP used in real-world applications?
4. What is Artificial Intelligence?
5. How does a machine learning agent learn?
6. What is Docker and how does containerization work?

7. **How does the RAG pipeline extract answers from context?**
### Example Output

**Question:** What is HP printer sales in 2011 Q4?

**Answer:** HP printer sales in 2011 Q4 were up by 30%.

**Question:** What is HP printer sales in 2023 Q1?

**Answer:** I do not know based on the provided context.

--- 

## 🔧 RAG Pipeline Fix Notes
This project was fixed to resolve an issue where the LLM (llama3.2:1b, 1B parameters) was answering I do not know even when the answer was explicitly available in the retrieved context.

### Root Cause
The 1B parameter model was being overwhelmed when 3 document chunks were retrieved (k=3) and struggled to extract information from the verbose prompt template with 5 instruction steps.

### Fixes Applied
1. **Reduced retriever from k=3 to k=1**: Only the most relevant document is retrieved, preventing model confusion from irrelevant content. The sales dataset had 3 documents, but only 1 was relevant to each question.
2. **Simplified prompt template**: Replaced the 5-instruction-block format with a concise 2-sentence format suitable for small parameter models:
   ```
   Answer the question based on the context below.

   If the answer is in the context, give a direct and concise answer.
   If the answer is NOT in the context, say I do not know based on the provided context.

   Context: {context}
   Question: {question}

   Answer:
   ```
3. **Removed explicit num_ctx specification**: Let Ollama manage the context window automatically, preventing CPU memory allocation errors on 4GB RAM systems.
4. **Added num_thread=2**: Utilizes 2 CPU threads for inference on CPU-only systems.
5. **Added fallback testing**: The pipeline now tests both cases questions with answers in context and questions without answers.

### Before vs After
| Question | Before (Broken) | After (Fixed) |
|---|---|---|
| What is HP printer sales in 2011 Q4 | I do not know | HP printer sales in 2011 Q4 were up by 30 || What is HP printer sales in 2023 Q1 | I do not know | I do not know based on the provided context |
### Key Changes File
- ChainsDemo/MathChainDemo2.py - RAG pipeline with fixes applied


### Example Output

**Question:**

What is reinforcement learning and how does it work?

**Answer:**

Reinforcement Learning is a type of machine learning in which an agent learns by interacting with its environment and receiving rewards or penalties. It improves its decisions through experience and is commonly used in robotics, gaming, and autonomous systems.

---

## ✨ Key Features

- Local LLM execution using Ollama.
- Document-based question answering.
- Multiple document loader support.
- Semantic search using vector embeddings.
- Persistent vector storage with ChromaDB.
- Context-aware answer generation.
- Hugging Face embedding integration.
- No OpenAI or Anthropic API key required for the local setup.
- Retrieval of relevant source documents.

---

## 🚀 Future Improvements

- Support PDF and DOCX document uploads.
- Build an interactive chatbot interface using Streamlit.
- Support multiple documents.
- Add conversation memory using modern LangChain APIs.
- Implement document citation and source tracking.
- Improve retrieval using hybrid search.
- Build a web-based RAG chatbot.

---

## 🔐 Privacy

This project uses a locally running Llama model through Ollama.

Documents and questions are processed locally by the application, while the Hugging Face embedding model may need an initial internet connection to download its model files.

No Anthropic or OpenAI API key is required for the local Ollama-based setup.

---

## 📚 Useful Resources

- [Python Documentation](https://docs.python.org/3/)
- [LangChain Documentation](https://docs.langchain.com/)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face](https://huggingface.co/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Sentence Transformers](https://www.sbert.net/)

---

## 👨‍💻 Author

**Bibek Pandey**

GitHub: https://github.com/bibekpandey0521

---

## 📜 License

This project is intended for educational and learning purposes.

---

⭐ If you find this project useful, consider giving it a star on GitHub!

---

## CrewAI Website Research Example

The `Tools and Agents/CrewAI_UseCase_WebScrapping.py` example answers a question using website text scraped at runtime. It uses CrewAI with a local Ollama model.

### Workflow

```mermaid
flowchart LR
    A[Website] --> B[Scrape page text]
    B --> C[Save to Data/ai.txt]
    C --> D[Find relevant passages]
    D --> E[Ask CrewAI using retrieved passages]
    E --> F[Print answer]
```

1. **Scrape:** `ScrapeWebsiteTool` reads the configured source page.
2. **Save:** The page text is written to `Tools and Agents/Data/ai.txt`.
3. **Search:** `TXTSearchTool` uses Sentence Transformers embeddings and ChromaDB to find relevant passages.
4. **Answer:** A CrewAI educator agent uses the retrieved passages and local Ollama model to prepare a response.

### Setup

Use Python 3.10, 3.11, 3.12, or 3.13. Create a Python 3.13 virtual environment in the `Tools and Agents` folder and install its dependencies with `uv`:

```bash
uv venv --python 3.13 "Tools and Agents/.venv"
uv pip install --python "Tools and Agents/.venv/Scripts/python.exe" -r "Tools and Agents/requirements.txt"
```

VS Code is configured to use this environment. If it is already open, select **Python: Select Interpreter** and choose `Tools and Agents/.venv` to refresh Pylance.

Install [Ollama](https://ollama.com/download), start it, and download the configured model:

```bash
ollama pull llama3.2:1b
```

### Run

From the project root, run:

```bash
python "Tools and Agents/CrewAI_UseCase_WebScrapping.py"
```

To customize the example, edit `WEBSITE_URL` or `QUESTION` near the top of the Python file. Scraped content is saved beside the script in the `Data` folder.
