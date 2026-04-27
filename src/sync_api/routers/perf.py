import time

from fastapi import APIRouter

router = APIRouter(tags=["performance"])


@router.get("/slow")
def slow(ms: int = 100):
    time.sleep(ms / 1000)
    return {"slept_ms": ms, "mode": "sync"}
