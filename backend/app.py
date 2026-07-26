from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from routes import router
from utils.file_loader import dataset_loader


# ---------------------------------------------------------
# Logging
# ---------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ---------------------------------------------------------
# FastAPI Lifespan
# ---------------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting DrugSafetyAI Backend...")

    # Load all datasets once
    dataset_loader.load_all()

    logger.info("All datasets loaded successfully.")

    yield

    logger.info("Shutting down DrugSafetyAI Backend...")


# ---------------------------------------------------------
# FastAPI App
# ---------------------------------------------------------

app = FastAPI(
    title="DrugSafetyAI",
    description="AI-powered Drug Safety Analysis API",
    version="1.0.0",
    lifespan=lifespan
)


# ---------------------------------------------------------
# Register Routes
# ---------------------------------------------------------

app.include_router(router)


# ---------------------------------------------------------
# Root Endpoint
# ---------------------------------------------------------

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "DrugSafetyAI",
        "version": "1.0.0"
    }