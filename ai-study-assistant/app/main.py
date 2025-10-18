from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from .extractors import extract_text_from_pdf, extract_text_from_docx, extract_text_from_txt
from .processing import clean_whitespace, chunk_text
from .llm_service import summarize_text, generate_quiz, embed_texts, SimpleVectorStore
from .core import settings

app = FastAPI(title="AI Study Assistant")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def homepage():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    content_type = file.content_type.lower()
    if file.filename.endswith(".pdf") or "pdf" in content_type:
        text = extract_text_from_pdf(contents)
    elif file.filename.endswith(".docx") or "word" in content_type:
        text = extract_text_from_docx(contents)
    else:
        # assume text
        try:
            text = extract_text_from_txt(contents)
        except Exception:
            text = ""

    text = clean_whitespace(text)
    if not text:
        return JSONResponse({"error": "no text extracted"}, status_code=400)

    # chunk + summarise first chunk or all
    chunks = chunk_text(text, max_tokens_approx=600, overlap=80)
    # For summary keep first N chunks (or combine top chunks after embeddings)
    combined_preview = "\n\n".join(chunks[:3])
    summary = summarize_text(combined_preview)

    # generate quiz asynchronously (but we call synchronously here)
    quiz = generate_quiz(combined_preview, num_questions=8)

    return {"summary": summary, "quiz": quiz, "chunks_count": len(chunks)}


@app.post("/api/notes")
async def notes_from_text(text: str = Form(...)):
    cleaned = clean_whitespace(text)
    return {"notes": summarize_text(cleaned)}


@app.post("/api/quiz")
async def quiz_from_text(text: str = Form(...), num_questions: int = Form(6)):
    cleaned = clean_whitespace(text)
    return {"quiz": generate_quiz(cleaned, num_questions=num_questions)}


# Small health endpoint
@app.get("/api/health")
async def health():
    return {"status": "ok"}