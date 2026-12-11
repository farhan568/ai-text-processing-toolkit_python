from fastapi import FastAPI, HTTPException, Request
from ai_text_processing_toolkit.text_service import summarize_text
from ai_text_processing_toolkit.schemas import *
from ai_text_processing_toolkit.exceptions import *
from fastapi.responses import JSONResponse

app = FastAPI(
    title="AI Text Processing Toolkit",
    description="An API for AI-powered text processing.",
    version="1.0.0",
)


@app.exception_handler(AIProviderError)
async def ai_provider_exception_handler(
    request: Request,
    exc: AIProviderError,
):
    return JSONResponse(
        status_code=503,
        content={"detail": "AI service is temporarily unavailable."},
    )


@app.get("/")
def root():
    return {"message": "Welcome to AI Text Processing Toolkit"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/summarize", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    # try:
    #     summary = summarize_text(request.text)

    #     return SummarizeResponse(summary=summary)

    # except AIProviderError:
    #     raise HTTPException(
    #         status_code=503,
    #         detail="AI service is temporarily unavailable.",
    #     )
    summary = summarize_text(request.text)

    return SummarizeResponse(summary=summary)
