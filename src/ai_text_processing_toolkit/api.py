from fastapi import FastAPI
from ai_text_processing_toolkit.text_service import summarize_text
from ai_text_processing_toolkit.schemas import *

app = FastAPI(
    title="AI Text Processing Toolkit",
    description="An API for AI-powered text processing.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Welcome to AI Text Processing Toolkit"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/summarize", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    summary = summarize_text(request.text)

    return SummarizeResponse(summary=summary)