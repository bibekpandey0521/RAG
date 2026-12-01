# Chains

A chain connects tasks: one step's result becomes the next step's input.

```mermaid
flowchart LR
 A[Input] --> B[Prompt] --> C[Model] --> D[Output] --> E[Next step]
```

| Scripts | Explore |
|---|---|
| [SingleChain.py](SingleChain.py) | One prompt and model call. |
| [SequentialChain.py](SequentialChain.py), [SequentialChain2.py](SequentialChain2.py), [SimpleSquentialChain.py](SimpleSquentialChain.py) | Multiple steps in sequence. |
| [RouterChainDemo.py](RouterChainDemo.py), [LLMRouterChainDemo.py](LLMRouterChainDemo.py) | Choose a path based on input. |
| [MathChainDemo.py](MathChainDemo.py), [MathChainDemo2.py](MathChainDemo2.py) | Math-focused examples. |
| [SQLChain.py](SQLChain.py), [SQLChain2.Py](SQLChain2.Py) | Ask questions about SQL data. |

Try `python "ChainsDemo/SingleChain.py"`. Some scripts need Ollama, credentials, or a database. Dependencies and APIs vary, so inspect the selected script first.
