from fastapi import FastAPI, HTTPException
import logging

from .logging import setup_logging
from .models import VectorizerRequest


setup_logging()
logger = logging.getLogger("vectorizations")


app = FastAPI(
    title="Murmurations Vectorizor",
    version="0.1.0",
)

@app.on_event("startup")
def startup():
    logger.info("Starting vectorizations service")


@app.get("/vectors")
def get_vectors():
    return ""

@app.get("/vectors/{vector_id}")
def get_vector_metadata(vector_id: str):
    return ""

@app.get("vectors/{vector_id}/data")
def load_vectors(vector_id: str):
    return ""

@app.post("/vectors/build")
def build_vectorizer(request: VectorizerRequest):
    return ""

app.post("/vectors/{vector_id}/build")
def index_vecotrizer():
    return ""
