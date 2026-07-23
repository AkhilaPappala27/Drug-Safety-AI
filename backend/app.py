from fastapi import FastAPI
from routes import router

app = FastAPI(
    title="Drug Safety AI",
    description="API for detecting drug interactions",
    version="1.0.0"
)

app.include_router(router)