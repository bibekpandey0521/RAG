# Chunking Methods

Chunking breaks a long text into smaller pieces. This makes it easier to search and helps fit useful context into a model's input.

```mermaid
flowchart LR
 A[Long document] --> B[Splitter]
 B --> C[Chunk 1]
 B --> D[Chunk 2]
 B --> E[Chunk 3]
 C --> F[Search or RAG]
 D --> F
 E --> F
```

| Script | Method |
|---|---|
| [CharacterTextSplitter.py](CharacterTextSplitter.py) | Split around chosen characters. |
| [RecursiveTextSplitter.py](RecursiveTextSplitter.py) | Try separators in order for sensible chunks. |
| [MarkdownHeaderTextSplitter.py](MarkdownHeaderTextSplitter.py) | Use Markdown headings as section boundaries. |
| [TokenSplitter.py](TokenSplitter.py) | Split based on model tokens. |

Try `python "Chunking Methods Demo/RecursiveTextSplitter.py"`. Change chunk size or overlap and compare the output. Check imports for needed packages.
