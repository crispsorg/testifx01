"""
testifx01 - FastAPI Application
"""
from fastapi import FastAPI
from app.routers import items

app = FastAPI(
    title="testifx01",
    description="A FastAPI application",
    version="0.1.0",
)

app.include_router(items.router, prefix="/items", tags=["items"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Welcome to testifx01"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
