from fastapi import APIRouter

router = APIRouter(
    prefix="/api/planning",
    tags=["Project Planning"]
)


@router.get("/test")
def test_planning():
    return {
        "success": True,
        "message": "Project Planning module is connected",
        "data": {
            "module": "Project Planning",
            "status": "Working"
        }
    }