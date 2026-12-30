
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from backend.ai_recommender import (
    generate_recommendations,
    generate_rag_answer
)

from backend.resume_processor import extract_resume_text
from backend.matching_engine import match_resume
from backend.rag_engine import retrieve_relevant_chunks
from backend.intent_classifier import classify_career_intent

import os
import shutil
import uuid


app = FastAPI(
    title="AI Resume Analyzer",
    description="Universal AI Career Advisor with Resume Matching and RAG",
    version="2.0.0"
)


# Temporary resume storage
uploaded_resume_text = ""


# Upload directory
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Request models
class MatchRequest(BaseModel):
    resume_text: str
    job_description: str


class JobRequest(BaseModel):
    job_description: str


class ChatRequest(BaseModel):
    question: str
    job_description: str = ""
    chat_history: list[dict] = []


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to Universal AI Career Advisor"
    }


# Upload Resume API
@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):

    global uploaded_resume_text

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = os.path.join(
        UPLOAD_FOLDER,
        f"{uuid.uuid4().hex}.pdf"
    )

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        resume_text = extract_resume_text(file_path)

        if not resume_text.strip():
            os.remove(file_path)

            raise HTTPException(
                status_code=422,
                detail="No readable text found in the PDF."
            )

        uploaded_resume_text = resume_text

        return {
            "message": "Resume uploaded successfully",
            "filename": file.filename,
            "characters_extracted": len(resume_text),
            "resume_text": resume_text
        }

    finally:
        await file.close()


# Direct Resume and Job Description Matching API
@app.post("/analysis/match")
def analyze_resume(request: MatchRequest):

    result = match_resume(
        request.resume_text,
        request.job_description
    )

    return result


# Match Previously Uploaded Resume API
@app.post("/analysis/match-uploaded-resume")
def match_uploaded_resume(request: JobRequest):

    if not uploaded_resume_text:
        raise HTTPException(
            status_code=400,
            detail="Please upload a resume first"
        )

    result = match_resume(
        uploaded_resume_text,
        request.job_description
    )

    return result


# Gemini AI Recommendations API
@app.post("/agent/recommendations")
def get_ai_recommendations(request: JobRequest):

    if not uploaded_resume_text:
        raise HTTPException(
            status_code=400,
            detail="Please upload a resume first"
        )

    match_result = match_resume(
        uploaded_resume_text,
        request.job_description
    )

    if "compatibility_score" not in match_result:
        raise HTTPException(
            status_code=400,
            detail="No recognized skills found in job description"
        )

    try:
        recommendations = generate_recommendations(
            uploaded_resume_text,
            request.job_description,
            match_result
        )

        return {
            "match_result": match_result,
            "ai_recommendations": recommendations
        }

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI recommendation service failed: {str(error)}"
        )


# Universal AI Career Advisor
@app.post("/agent/chat")
def chat_with_resume(request: ChatRequest):

    if not uploaded_resume_text:
        raise HTTPException(
            status_code=400,
            detail="Please upload a resume first"
        )

    try:

        # Step 1: Identify user's intent
        intent = classify_career_intent(
            request.question
        )

        # Step 2: Retrieve relevant resume information
        relevant_chunks = retrieve_relevant_chunks(
            uploaded_resume_text,
            request.question
        )

        # Step 3: Generate a personalized response
        answer = generate_rag_answer(
        question=request.question,
        relevant_chunks=relevant_chunks,
        intent=intent,
        job_description=request.job_description,
        chat_history=request.chat_history
        )

        return {
            "question": request.question,
            "detected_intent": intent,
            "retrieved_chunks": relevant_chunks,
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI career advisor failed: {str(error)}"
        )
