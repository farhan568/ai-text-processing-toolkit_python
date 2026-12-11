import logging
import uuid
from fastapi import FastAPI, HTTPException, Request, Depends
from ai_text_processing_toolkit.logging_config import setup_logging
from ai_text_processing_toolkit.text_service import *
from ai_text_processing_toolkit.schemas import *
from ai_text_processing_toolkit.exceptions import *
from fastapi.responses import JSONResponse


setup_logging()

logger = logging.getLogger(__name__)


app = FastAPI(
    title="AI Text Processing Toolkit",
    description="An API for AI-powered text processing.",
    version="1.0.0",
)


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = str(uuid.uuid4())

    request.state.request_id = request_id

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id

    return response


def get_request_id(request: Request) -> str:
    return request.state.request_id


@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception,
):
    logger.exception(
        "Unexpected error occurred: %s",
        exc,
    )

    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected error occurred."},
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
def summarize(request: SummarizeRequest, request_id: str = Depends(get_request_id)):
    # try:
    #     summary = summarize_text(request.text)

    #     return SummarizeResponse(summary=summary)

    # except AIProviderError:
    #     raise HTTPException(
    #         status_code=503,
    #         detail="AI service is temporarily unavailable.",
    #     )
    summary = summarize_text(request.text, request_id=request_id)

    return SummarizeResponse(summary=summary)


@app.post("/rewrite", response_model=RewriteResponse)
def rewrite(
    request: RewriteRequest,
    request_id: str = Depends(get_request_id),
):
    rewritten_text = rewrite_text(
        request.text,
        tone=request.tone,
        request_id=request_id,
    )

    return RewriteResponse(
        rewritten_text=rewritten_text,
    )
