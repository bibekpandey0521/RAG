# Tools and Agents

An agent is an AI worker with a role and goal. A tool lets it perform an action, such as reading a file or searching text.

## Website question answering

```mermaid
flowchart LR
 A[Website] --> B[Scrape page]
 B --> C[Save text to Data/ai.txt]
 C --> D[Find useful passages]
 E[Question] --> D
 D --> F[CrewAI agent plus Ollama]
 F --> G[Answer]
```

| Script | Purpose |
|---|---|
| [CrewAI_UseCase_WebScrapping.py](CrewAI_UseCase_WebScrapping.py) | Scrape a page, search its text, and answer with a local model. |
| [CrewAI_UseCase_Personalized_Email_Draft.py](CrewAI_UseCase_Personalized_Email_Draft.py) | Agent workflow for drafting an email. |

## Setup
This folder's [requirements.txt](requirements.txt) lists its Python packages. From the repository root in PowerShell:

```powershell
python -m venv "Tools and Agents/.venv"
& "Tools and Agents/.venv/Scripts/Activate.ps1"
python -m pip install -r "Tools and Agents/requirements.txt"
ollama pull llama3.2:1b
```

Install and start [Ollama](https://ollama.com/) first. Then run `python "Tools and Agents/CrewAI_UseCase_WebScrapping.py"`. The URL and question are near the top of the script. It needs internet to scrape and saves text under `Tools and Agents/Data`. Check the email script configuration before running. Keep credentials out of source code.
