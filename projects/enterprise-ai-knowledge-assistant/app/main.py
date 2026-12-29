
from fastapi import FastAPI

app = FastAPI(
    title="Enterprise AI Knowledge Assistant",
    description="AI-powered enterprise document search and question answering",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "Enterprise AI Knowledge Assistant",
        "message": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "knowledge-assistant"
    }
