# Conversation Memory

A model does not automatically remember earlier calls. An application can send earlier messages along with a new question.

```mermaid
flowchart LR
 A[Earlier messages] --> B[Memory]
 C[New question] --> D[Prompt with context]
 B --> D
 D --> E[Model]
 E --> F[Answer]
 F --> B
```

| Script | Memory style |
|---|---|
| [ConversationBufferMemory.py](ConversationBufferMemory.py) | Keep messages in a buffer. |
| [ConversationBufferWindowMemory.py](ConversationBufferWindowMemory.py) | Keep a limited number of recent messages. |
| [ConversationSummaryMemory.py](ConversationSummaryMemory.py) | Represent earlier conversation with a summary. |

Try `python "Memory/ConversationBufferMemory.py"`. Check imports and model settings first. Keeping more history adds context but uses more model input.
