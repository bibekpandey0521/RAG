# RAG: Ask Questions About Documents

RAG means Retrieval-Augmented Generation. The app finds relevant passages, then gives them to a language model to help answer your question.

```mermaid
flowchart LR
 A[Document] --> B[Split into chunks]
 B --> C[Create embeddings]
 C --> D[(Search index)]
 E[Question] --> F[Find relevant chunks]
 D --> F
 F --> G[Question plus context]
 G --> H[Language model]
 H --> I[Answer]
```

An embedding is a numerical representation of text meaning. Similarity search uses it to find passages related to a question.

[RAG.py](RAG.py) demonstrates text splitting, embeddings, and retrieval. Its imports include Hugging Face, Chroma, and model integrations. Install the packages imported by the script and make sure Ollama is running with `llama3.2:latest` available. The current script also reads `API_KEY` from the environment at startup and assigns it to `ANTHROPIC_API_KEY`, although its active model is Ollama. If startup fails on that configuration, set `API_KEY` locally or adjust the script to remove the unused Anthropic setup. Then try `python "RAG/RAG.py"`. Keep credentials out of source code.

Tip: If an answer is wrong, inspect the retrieved passages. RAG can only use information supplied and found.
