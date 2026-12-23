from fastapi import APIRouter

router = APIRouter(
    prefix="/api/safety",
    tags=["Safety Monitoring"]
)


@router.get("/test")
def test_safety():
    return {
        "success": True,
        "message": "Safety Monitoring module is connected",
        "data": {
            "module": "Safety Monitoring",
            "status": "Working"
        }
    }