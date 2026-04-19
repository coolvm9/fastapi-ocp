from fastapi import FastAPI

from app.ocr import router as ocr_router

app = FastAPI(title="FastAPI OCR")

app.include_router(ocr_router)

