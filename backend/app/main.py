from fastapi import FastAPI, UploadFile, File
from app.resume_parser import extract_text
from app.ai_analyzer import analyze_resume

app = FastAPI(title='AI Resume Analyzer')

@app.get('/')
def home():
    return {'message':'AI Resume Analyzer API running'}

@app.post('/analyze')
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    text = extract_text(content, file.filename)
    return {'analysis': analyze_resume(text)}
from fastapi import Body
from app.services.embedding_service import create_embedding
from app.services.rag_service import retrieve_context


@app.post("/match-job")
def match_job(
    job_description:str = Body(...)
):

    embedding = create_embedding(
        job_description
    )


    context = retrieve_context(
        db,
        embedding
    )


    return {
        "context":context
    }
    from fastapi import Body

from app.services.job_match_service import (
    analyze_job_match
)


@app.post("/job-match")
def job_match(

    resume_text: str = Body(...),

    job_description: str = Body(...)

):

    result = analyze_job_match(
        resume_text,
        job_description
    )


    return result