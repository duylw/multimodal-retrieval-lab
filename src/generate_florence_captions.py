"""Generate raw English Florence-2 captions for all dataset images."""
from __future__ import annotations
import csv
from pathlib import Path
import torch
from PIL import Image, ImageOps
import transformers
from transformers import AutoModelForCausalLM, AutoProcessor
from transformers.configuration_utils import PretrainedConfig

# Florence-2 remote config still expects this legacy Transformers config attribute.
if not hasattr(PretrainedConfig, "forced_bos_token_id"):
    PretrainedConfig.forced_bos_token_id = None

if int(transformers.__version__.split(".")[0]) >= 5:
    raise SystemExit("Florence-2 remote code in this project requires Transformers 4.x. Run `pip install -r requirements.txt` first.")

ROOT = Path(__file__).resolve().parents[1]
FLORENCE_ID = "microsoft/Florence-2-base"


def main():
    with (ROOT / "data/metadata.csv").open(encoding="utf-8-sig", newline="") as f:
        metadata = {r["image_id"]: r for r in csv.DictReader(f)}
    image_ids = sorted(metadata)
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    print(f"Device: {device}; images: {len(image_ids)}", flush=True)

    print(f"Loading {FLORENCE_ID}...")
    florence_processor = AutoProcessor.from_pretrained(FLORENCE_ID, trust_remote_code=True)
    florence = AutoModelForCausalLM.from_pretrained(FLORENCE_ID, trust_remote_code=True, attn_implementation="eager").to(device).eval()
    florence_results = {}
    for index, iid in enumerate(image_ids, 1):
        row = metadata[iid]
        with Image.open(ROOT / row["filename"]) as im:
            image = im.convert("RGB")
            original_size = (image.width, image.height)
            # Florence-2 vision tower expects square image features.
            model_image = ImageOps.fit(image, (768, 768), method=Image.Resampling.BICUBIC)
            inputs = florence_processor(text="<DETAILED_CAPTION>", images=model_image, return_tensors="pt").to(device)
            inputs["pixel_values"] = inputs["pixel_values"].to(dtype=florence.dtype)
            with torch.inference_mode():
                generated = florence.generate(**inputs, max_new_tokens=128, num_beams=3)
            decoded = florence_processor.batch_decode(generated, skip_special_tokens=False)[0]
            parsed = florence_processor.post_process_generation(decoded, task="<DETAILED_CAPTION>", image_size=original_size)
            florence_results[iid] = str(parsed.get("<DETAILED_CAPTION>", parsed))
        print(f"Florence {index}/{len(image_ids)} · {iid}: {florence_results[iid]}", flush=True)
    del florence, florence_processor
    if device == "mps": torch.mps.empty_cache()
    out = ROOT / "results/caption_model_full.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["image_id", "filename", "dish_name", "dish_name_en", "florence_caption"])
        writer.writeheader()
        for index, iid in enumerate(image_ids, 1):
            row = metadata[iid]
            writer.writerow({"image_id": iid, "filename": row["filename"], "dish_name": row["dish_name"], "dish_name_en": row.get("dish_name_en", ""), "florence_caption": florence_results[iid]})
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
