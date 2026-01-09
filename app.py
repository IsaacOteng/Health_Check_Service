from fastapi import FastAPI
from routes.health import router as health_router

app = FastAPI(title="Simple Health Check Service")

# This is where I include the health check router
app.include_router(health_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
