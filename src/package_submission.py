"""Validate the required deliverables and create a focused submission ZIP."""
from __future__ import annotations

import csv
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def package() -> None:
    metadata = read_csv(ROOT / "data/metadata.csv")
    queries = read_csv(ROOT / "data/queries.csv")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    missing_images = [row["filename"] for row in metadata if not (ROOT / row["filename"]).is_file()]
    missing_sources = [row["image_id"] for row in metadata if not row["source_url"].strip()]
    missing_member_names = "Cần bổ sung tên thành viên nhóm" in readme
    if len(metadata) != 50 or len(queries) != 10 or missing_images or missing_sources or missing_member_names:
        raise SystemExit(
            "Chưa thể đóng gói: "
            f"metadata={len(metadata)}/50, truy vấn={len(queries)}/10, "
            f"ảnh thiếu={len(missing_images)}, URL nguồn thiếu={len(missing_sources)}, "
            f"tên thành viên={'chưa điền' if missing_member_names else 'đã có'}"
        )

    required = [
        "README.md", "requirements.txt", "app.py",
        "src/__init__.py", "src/bm25_search.py", "src/siglip2_search.py",
        "src/evaluate.py", "src/generate_florence_captions.py",
        "data/metadata.csv", "data/queries.csv",
        "embeddings/image_ids.txt", "embeddings/siglip2_imgs.npy",
        "results/caption_model_full.csv", "results/comparison_table.md",
        "results/results.json",
    ]
    missing = [name for name in required if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("Thiếu file cần nộp: " + ", ".join(missing))

    files = [ROOT / name for name in required]
    files.extend(ROOT / row["filename"] for row in metadata)
    archive = ROOT / "submission.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as output:
        for path in files:
            output.write(path, path.relative_to(ROOT))
    print(archive)


if __name__ == "__main__":
    package()
