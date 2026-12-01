# Prompt Engineering

Learn how instructions shape an AI response. A template may have placeholders such as `{question}` that the program fills before calling the model.

```mermaid
flowchart LR
 A[Instructions] --> C[Prompt template]
 B[Your data] --> C
 C --> D[AI model]
 D --> E[Response]
```

| Script | Idea |
|---|---|
| [BasicPrompt.py](BasicPrompt.py) | Basic prompt template. |
| [RoleTaskContextPrompt.py](RoleTaskContextPrompt.py) | Organize role, task, and context. |
| [FewShot.py](FewShot.py) | Use examples to guide an answer. |
| [ChainOfThought.py](ChainOfThought.py) | Reasoning-oriented instructions. |
| [ConstrainedOutputPrompting.py](ConstrainedOutputPrompting.py) | Request a specific output format. |

Try `python "PromptEngineering/BasicPrompt.py"` from the repository root. Check imports for packages and check model settings. Some scripts use Ollama. Change one instruction at a time and compare responses. Never put real API keys in source code.
