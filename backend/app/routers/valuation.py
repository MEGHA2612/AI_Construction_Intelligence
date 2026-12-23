from fastapi import APIRouter

router = APIRouter(
    prefix="/api/valuation",
    tags=["Real Estate Valuation"]
)


@router.get("/test")
def test_valuation():
    return {
        "success": True,
        "message": "Real Estate Valuation module is connected",
        "data": {
            "module": "Real Estate Valuation",
            "status": "Working"
        }
    }