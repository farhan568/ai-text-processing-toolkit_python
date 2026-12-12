import logging
import uuid
from fastapi import FastAPI, HTTPException, Request, Depends, APIRouter
from ai_text_processing_toolkit.logging_config import setup_logging
from ai_text_processing_toolkit.text_service import *
from ai_text_processing_toolkit.schemas import *
from ai_text_processing_toolkit.exceptions import *
from fastapi.responses import JSONResponse
from ai_text_processing_toolkit.dependencies import verify_api_key

from ai_text_processing_toolkit.routers import health, text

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


app.include_router(router=health.router)
app.include_router(router=text.router)
