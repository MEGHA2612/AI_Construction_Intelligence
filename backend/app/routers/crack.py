from fastapi import APIRouter

router = APIRouter(
    prefix="/api/crack",
    tags=["Crack Detection"]
)


@router.get("/test")
def test_crack():
    return {
        "success": True,
        "message": "Crack Detection module is connected",
        "data": {
            "module": "Crack Detection",
            "status": "Working"
        }
    }