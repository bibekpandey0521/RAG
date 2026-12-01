# GenAI Learning Lab

Beginner friendly Python examples for learning how AI applications work. These folders are separate exercises; pick one topic, read its guide, and run one script.

| Learn about | Guide |
|---|---|
| Prompts | [Prompt Engineering](PromptEngineering/README.md) |
| Reading files | [Document Loaders](DocumentLoaders/README.md) |
| Splitting text | [Chunking](Chunking%20Methods%20Demo/README.md) |
| Chat history | [Memory](Memory/README.md) |
| Connected steps | [Chains](ChainsDemo/README.md) |
| Document question answering | [RAG](RAG/README.md) |
| Agents and tools | [Tools and Agents](Tools%20and%20Agents/README.md) |

```mermaid
flowchart LR
 A[Prompt] --> B[Chain and model]
 C[Load documents] --> D[Split text]
 D --> E[Search relevant passages]
 E --> F[RAG answer]
 G[Memory] --> B
 H[Agent] --> I[Use tools]
```

## Get started
1. Install Python and open this repository in a terminal.
2. Choose a folder above and read its README.
3. Check the selected script for packages, model, and input files.
4. Run it from the repository root, for example: `python "PromptEngineering/BasicPrompt.py"`.

Some examples use [Ollama](https://ollama.com/) locally; others need extra packages, input files, or an API key. Keep credentials local and never commit them. The requirements file in **Tools and Agents** applies to that folder only.

## Glossary
- **Prompt:** Instructions sent to an AI.
- **LLM:** A model that reads and generates text.
- **Chain:** Connected tasks, where one output feeds the next.
- **Embedding:** Numbers representing text meaning, useful for finding similar text.
- **RAG:** Search your information, then provide relevant passages to an LLM to help it answer.
- **Agent:** An AI worker that can use tools to complete a task.
