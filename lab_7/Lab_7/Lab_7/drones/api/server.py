from fastapi import FastAPI
from .endpoints import router
import uvicorn


app = FastAPI(
    title="Drone Mission Control API",
    description="API for managing drone missions with design patterns",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Drone Mission Control API",
        "version": "1.0.0",
        "endpoints": {
            "POST /mission/run": "Execute a mission",
            "GET /mission/status/{id}": "Get mission status",
            "GET /mission/result/{id}": "Get mission result"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


def start_server(host: str = "0.0.0.0", port: int = 8000):
    """Start the API server"""
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    start_server()