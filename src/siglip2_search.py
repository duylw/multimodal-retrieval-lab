"""SigLIP 2 semantic retrieval; image vectors are precomputed once."""
from __future__ import annotations
import csv
from pathlib import Path
import numpy as np
import torch
from transformers import AutoModel, AutoProcessor

ROOT = Path(__file__).resolve().parents[1]
MODEL_ID = "google/siglip2-base-patch16-256"
_processor = _model = _image_ids = _image_vectors = None

def _load():
    global _processor, _model, _image_ids, _image_vectors
    if _model is not None: return
    _processor = AutoProcessor.from_pretrained(MODEL_ID)
    _model = AutoModel.from_pretrained(MODEL_ID).eval()
    _image_vectors = np.load(ROOT / "embeddings/siglip2_imgs.npy")
    with (ROOT / "embeddings/image_ids.txt").open(encoding="utf-8") as f:
        _image_ids = [line.strip() for line in f if line.strip()]
    if len(_image_ids) != len(_image_vectors): raise ValueError("Embedding/image ID count mismatch")

def _feature_tensor(output):
    """Support Transformers releases returning either features or model outputs."""
    if isinstance(output, torch.Tensor):
        return output
    if hasattr(output, "pooler_output") and output.pooler_output is not None:
        return output.pooler_output
    if hasattr(output, "last_hidden_state"):
        return output.last_hidden_state[:, 0]
    raise TypeError(f"Unexpected feature output: {type(output).__name__}")

def build_image_embeddings():
    """Encode every metadata image in order and persist normalized vectors."""
    global _processor, _model
    _processor = AutoProcessor.from_pretrained(MODEL_ID)
    _model = AutoModel.from_pretrained(MODEL_ID).eval()
    with (ROOT / "data/metadata.csv").open(encoding="utf-8-sig", newline="") as f: rows = list(csv.DictReader(f))
    vectors = []
    for row in rows:
        path = ROOT / row["filename"]
        from PIL import Image
        with Image.open(path).convert("RGB") as image:
            inputs = _processor(images=image, return_tensors="pt")
        with torch.inference_mode(): v = _feature_tensor(_model.get_image_features(**inputs))
        vectors.append(torch.nn.functional.normalize(v, dim=-1).cpu().numpy()[0])
    (ROOT / "embeddings").mkdir(exist_ok=True)
    np.save(ROOT / "embeddings/siglip2_imgs.npy", np.stack(vectors).astype("float32"))
    (ROOT / "embeddings/image_ids.txt").write_text("\n".join(r["image_id"] for r in rows) + "\n", encoding="utf-8")

def search_siglip2(query: str, top_k: int = 5):
    _load()
    inputs = _processor(text=[query.lower()], padding="max_length", max_length=64, truncation=True, return_tensors="pt")
    with torch.inference_mode(): q = torch.nn.functional.normalize(_feature_tensor(_model.get_text_features(**inputs)), dim=-1).cpu().numpy()[0]
    scores = _image_vectors @ q
    order = np.argsort(-scores, kind="stable")[:top_k]
    return [(str(_image_ids[i]), float(scores[i])) for i in order]

if __name__ == "__main__": build_image_embeddings()
