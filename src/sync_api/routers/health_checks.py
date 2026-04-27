from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def root():
    return {"message": "Bem-vindo à API FastAPI (sync)"}


@router.get("/health")
def health():
    return {"status": "ok", "mode": "sync"}
