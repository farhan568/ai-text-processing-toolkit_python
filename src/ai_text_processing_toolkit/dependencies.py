import secrets

from fastapi import Header, HTTPException, Request, status

from ai_text_processing_toolkit.config import get_config


def verify_api_key(
    x_api_key: str = Header(),
):
    config = get_config()

    if not secrets.compare_digest(
        x_api_key,
        config["app_api_key"],
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )


def get_request_id(request: Request) -> str:
    return request.state.request_id
