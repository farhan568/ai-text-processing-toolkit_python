from fastapi import APIRouter

router = APIRouter(
    tags=["Health"],
)


@router.get("/")
def root():
    return {"message": "Welcome to AI Text Processing Toolkit"}


@router.get("/health")
def health_check():
    return {"status": "healthy"}
