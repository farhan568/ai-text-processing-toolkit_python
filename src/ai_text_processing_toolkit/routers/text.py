from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from ai_text_processing_toolkit.dependencies import (
    get_request_id,
    verify_api_key,
)
from ai_text_processing_toolkit.llm_client import (
    generate_response_stream_async,
)
from ai_text_processing_toolkit.prompts.text_prompts import summarization_prompt
from ai_text_processing_toolkit.schemas import (
    RewriteRequest,
    RewriteResponse,
    SummarizeRequest,
    SummarizeResponse,
)
from ai_text_processing_toolkit.text_service import (
    rewrite_text,
    summarize_text,
)

router = APIRouter(
    prefix="/api",
    tags=["Text Processing"],
    dependencies=[Depends(verify_api_key)],
)


@router.post("/summarize", response_model=SummarizeResponse)
def summarize(
    request: SummarizeRequest,
    request_id: str = Depends(get_request_id),
):
    summary = summarize_text(request.text, request_id=request_id)

    return SummarizeResponse(summary=summary)


@router.post("/rewrite", response_model=RewriteResponse)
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


@router.post("/stream")
def stream_text(request: SummarizeRequest, request_id: str = Depends(get_request_id)):

    prompt = summarization_prompt(request.text)
    return StreamingResponse(
        generate_response_stream_async(prompt),
        media_type="text/plain",
    )
