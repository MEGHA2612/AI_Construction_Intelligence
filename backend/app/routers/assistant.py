from fastapi import APIRouter

router = APIRouter(
    prefix="/api/assistant",
    tags=["Construction AI Assistant"]
)


@router.get("/test")
def test_assistant():
    return {
        "success": True,
        "message": "Construction AI Assistant module is connected",
        "data": {
            "module": "Construction AI Assistant",
            "status": "Working"
        }
    }