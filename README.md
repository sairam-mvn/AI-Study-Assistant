# AI Study Assistant

A web-based AI-powered study assistant that helps users summarize documents, generate quizzes, and create embeddings for text retrieval using OpenAI's GPT models. Built with **FastAPI**, **Python**, and **FAISS** for vector search.

---

## Features

- Upload PDF or Word documents.
- Generate concise summaries (2-3 lines), bullet points, and key terms.
- Create quizzes with multiple-choice and short-answer questions.
- Store and search document embeddings using FAISS.
- Web interface for uploading files and viewing summaries/quizzes.

---

## Tech Stack

- **Backend**: FastAPI, Python
- **AI & NLP**: OpenAI GPT API
- **Vector Search**: FAISS
- **File Parsing**: PyPDF2, python-docx
- **Others**: Numpy, TQDM, LangChain

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ai-study-assistant.git
cd ai-study-assistant
```

---

Create a virtual environment and activate it:

- **python -m venv venv**Windows
- **Windows : venv\Scripts\activate**
- **macOS/Linux : source venv/bin/activate**

Install dependencies:

- **pip install -r requirements.txt**

  ***

  #Usage

1.  Run the FastAPI server:

```bash
uvicorn app.main:app --reload
```

2.  Open your browser and go to:

```bash
http://127.0.0.1:8000
```
