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
