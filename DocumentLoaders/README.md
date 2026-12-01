# Document Loaders

A loader reads a file and prepares text for a Python program. It may also provide metadata such as a PDF page number.

```mermaid
flowchart LR
 A[PDF, CSV, or HTML] --> B[Matching loader]
 B --> C[Text and metadata]
 C --> D[Split, search, or ask]
```

| Script | Input |
|---|---|
| [PDFLoader.py](PDFLoader.py) | PDF |
| [CSVLoader.py](CSVLoader.py) | CSV table |
| [HTMLoader.py](HTMLoader.py) | HTML page |

Try `python "DocumentLoaders/PDFLoader.py"`. Check its expected filename and place the sample file where expected, or edit the path. Install packages imported by the example if missing. Loading prepares content; it does not itself answer questions.
