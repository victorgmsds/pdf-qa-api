from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from pypdf import PdfReader
from pydantic import BaseModel
import io

from app.database import init_db, get_db, QAHistory
from app.groq import ask_groq
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # roda ao iniciar
    yield      # aplicação rodando
               # (código após o yield rodaria ao encerrar)

app = FastAPI(
    title="PDF Q&A API",
    description="Envie um PDF e faça perguntas sobre o conteúdo usando IA.",
    version="1.0.0",
    lifespan=lifespan
)

# ── Schema da requisição de pergunta ────────────────────────────────────────
class QuestionRequest(BaseModel):
    question: str

# ── Rota de health check ─────────────────────────────────────────────────────
@app.get("/")
def root():
    return {"status": "ok", "message": "PDF Q&A API está rodando!"}

# ── Rota principal: upload do PDF + pergunta ─────────────────────────────────
@app.post("/ask")
async def ask(
    question: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Valida se é PDF
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Envie um arquivo PDF.")

    # Extrai texto do PDF
    contents = await file.read()
    reader = PdfReader(io.BytesIO(contents))
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    if not text.strip():
        raise HTTPException(status_code=422, detail="Não foi possível extrair texto do PDF.")

    # Limita o contexto a 10.000 caracteres para economizar tokens
    context = text[:10000]

    # Chama o Claude
    answer = ask_groq(context=context, question=question)

    # Salva no banco
    record = QAHistory(
        filename=file.filename,
        question=question,
        answer=answer
    )
    db.add(record)
    db.commit()

    return {
        "filename": file.filename,
        "question": question,
        "answer": answer
    }

# ── Rota