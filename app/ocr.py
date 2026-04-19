import io
import os
from pathlib import Path

import numpy as np
from fastapi import APIRouter, HTTPException, UploadFile
from onnxtr.io import DocumentFile
from onnxtr.models import ocr_predictor
from onnxtr.models.engine import EngineConfig
from PIL import Image

router = APIRouter()

MODEL_CACHE_DIR = Path(__file__).resolve().parents[1] / "models" / "onnxtr-cache"
MODEL_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("ONNXTR_CACHE_DIR", str(MODEL_CACHE_DIR))

SUPPORTED_CONTENT_TYPES = {
    "image/png",
    "image/jpeg",
    "image/jpg",
    "image/gif",
    "image/tiff",
    "image/bmp",
    "image/webp",
    "application/pdf",
}

# Load model once at startup to avoid reloading on every request
_cpu_engine = EngineConfig(providers=["CPUExecutionProvider"])
_predictor = ocr_predictor(
    det_arch="fast_base",
    reco_arch="crnn_vgg16_bn",
    det_engine_cfg=_cpu_engine,
    reco_engine_cfg=_cpu_engine,
)


@router.post("/ocr")
async def run_ocr(file: UploadFile):
    if file.content_type not in SUPPORTED_CONTENT_TYPES:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported file type '{file.content_type}'. "
                   f"Supported types: {sorted(SUPPORTED_CONTENT_TYPES)}",
        )

    contents = await file.read()
    try:
        if file.content_type == "application/pdf":
            doc = DocumentFile.from_pdf(contents)
        else:
            image = Image.open(io.BytesIO(contents)).convert("RGB")
            # onnxtr accepts a list of page arrays directly for prediction.
            doc = [np.array(image)]

        result = _predictor(doc)
        # Flatten all words across pages -> blocks -> lines -> words
        words = [
            word.value
            for page in result.pages
            for block in page.blocks
            for line in block.lines
            for word in line.words
        ]
        text = " ".join(words)
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"OCR processing failed: {e}")

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "text": text.strip(),
    }
