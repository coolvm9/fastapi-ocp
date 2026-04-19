import os
from pathlib import Path

from onnxtr.models import ocr_predictor
from onnxtr.models.engine import EngineConfig


MODEL_CACHE_DIR = Path(__file__).resolve().parents[1] / "models" / "onnxtr-cache"
MODEL_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("ONNXTR_CACHE_DIR", str(MODEL_CACHE_DIR))


def preload_models() -> None:
    cpu_engine = EngineConfig(providers=["CPUExecutionProvider"])
    ocr_predictor(
        det_arch="fast_base",
        reco_arch="crnn_vgg16_bn",
        det_engine_cfg=cpu_engine,
        reco_engine_cfg=cpu_engine,
    )
    print(f"OnnxTR models are ready in: {MODEL_CACHE_DIR / 'models'}")


if __name__ == "__main__":
    preload_models()
