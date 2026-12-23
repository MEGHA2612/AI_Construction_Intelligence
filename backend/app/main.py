from fastapi import FastAPI

# Import all project routers
from app.routers import safety
from app.routers import crack
from app.routers import planning
from app.routers import valuation
from app.routers import assistant


# Create FastAPI application
app = FastAPI(
    title="AI-Powered Multimodal Construction Management and Intelligence System",
    description="An intelligent platform for construction safety, crack detection, project planning, real estate valuation and construction assistance.",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to the AI Construction Management System",
        "data": {
            "status": "Backend is running"
        }
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "success": True,
        "message": "Backend is healthy",
        "data": {
            "status": "OK"
        }
    }


# Register all module routers
app.include_router(safety.router)
app.include_router(crack.router)
app.include_router(planning.router)
app.include_router(valuation.router)
app.include_router(assistant.router)