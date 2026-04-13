import os
from fastapi import APIRouter, UploadFile, File
from app.services.rag_service import rag_pipeline
from app.services.whisper_service import transcribe_audio

router = APIRouter()


@router.post("/query")
async def query_handler(data: dict):
    query = data.get("query")

    if not query:
        return {"error": "Query is required"}

    return rag_pipeline(query)


@router.post("/voice-query")
async def voice_query(file: UploadFile = File(...)):

    os.makedirs("temp", exist_ok=True)

    file_path = f"temp/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Speech to text
    transcribed_text = transcribe_audio(file_path)

    # Existing RAG pipeline
    result = rag_pipeline(transcribed_text)

    result["transcription"] = transcribed_text

    return result