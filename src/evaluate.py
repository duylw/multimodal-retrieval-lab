"""Evaluate the two selected English food-image retrieval methods."""
from __future__ import annotations
import csv
import json
from pathlib import Path

from bm25_search import search_bm25_captions
from siglip2_search import search_siglip2

ROOT = Path(__file__).resolve().parents[1]
SYSTEMS = ["bm25_florence_synonyms", "siglip2"]
TITLES = {
    "bm25_florence_synonyms": "Florence-2 captions · BM25 + synonyms",
    "siglip2": "SigLIP 2 · direct image-text",
}


def read_rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def evaluate() -> None:
    queries = read_rows(ROOT / "data/queries.csv")
    metadata = {r["image_id"]: r for r in read_rows(ROOT / "data/metadata.csv")}
    generated = {r["image_id"]: r for r in read_rows(ROOT / "results/caption_model_full.csv")}
    florence = {iid: row["florence_caption"] for iid, row in generated.items()}
    if set(florence) != set(metadata):
        raise ValueError("Florence captions and metadata image IDs must match exactly")

    details = {}
    aggregate = {name: {"hit5": 0} for name in SYSTEMS}
    table_rows = []
    for query in queries:
        query_id = query["query_id"]
        truth = set(filter(None, query["ground_truth_ids"].split(";")))
        systems = {}
        found = search_bm25_captions(query["query_text"], florence, 5, expand_synonyms=True)
        systems["bm25_florence_synonyms"] = [
            {"id": iid, "score": score, "caption": caption} for iid, score, caption in found
        ]
        systems["siglip2"] = [
            {"id": iid, "score": score, "caption": ""}
            for iid, score in search_siglip2(query["query_text"], 5)
        ]
        details[query_id] = {"query": query["query_text"], "ground_truth": sorted(truth), "systems": systems}
        row = {"query_id": query_id, "query": query["query_text"], "ground_truth": truth}
        for name in SYSTEMS:
            ranked = systems[name]
            aggregate[name]["hit5"] += int(any(item["id"] in truth for item in ranked))
            row[name] = ranked
        table_rows.append(row)

    lines = [
        "# English food and drink retrieval evaluation", "",
        "## Hypothesis", "",
        "An overseas visitor can describe a dish or drink in English and retrieve a relevant image. We compare Florence-2 captions searched with BM25 and a fixed English synonym map against direct SigLIP 2 image-text search.", "",
        "Both methods use the same queries and image IDs. The labels are manually assigned and should be independently reviewed.", "",
        "| ID | English query | Relevant image IDs | Florence-2 BM25 + synonyms | SigLIP 2 |",
        "|---|---|---|---|---|",
    ]
    for row in table_rows:
        cells = []
        for name in SYSTEMS:
            ranked = row[name]
            ids = ", ".join(item["id"] for item in ranked) if ranked else "no match"
            hit = "✓" if any(item["id"] in row["ground_truth"] for item in ranked) else "✗"
            cells.append(f"{ids} ({hit})")
        lines.append(f"| {row['query_id']} | {row['query']} | {', '.join(sorted(row['ground_truth']))} | " + " | ".join(cells) + " |")
    n = len(queries)
    lines += ["", "## Summary", ""]
    for name in SYSTEMS:
        hit = aggregate[name]["hit5"]
        lines.append(f"- {TITLES[name]}: Hit@5 {hit}/{n} ({hit/n:.1%}).")
    lines += [
        "",
        "The synonym map is fixed in `src/bm25_search.py`. Results are preliminary because there are only 10 queries and relevance labels were assigned manually.",
        "",
        "## Case xử lý chưa tốt: Q08",
        "",
        "Query ‘A dish or snack with no visible meat’ has relevant IDs 011, 017, 038, 041, 043, 046, and 050. Neither method returns a relevant image in its top 5. Florence-2 + BM25 ranks beef pho (004) first, while SigLIP 2 ranks pork-filled rice rolls (013) first. The wording is a negation: BM25 still matches food and meat-related caption terms without modeling ‘no’, and SigLIP 2 also does not reliably enforce the absence of visible meat. This is one observed failure on the current small query set.",
        "",
    ]
    (ROOT / "results/comparison_table.md").write_text("\n".join(lines), encoding="utf-8")
    (ROOT / "results/results.json").write_text(json.dumps(details, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote evaluation for {n} English queries")
    for name in SYSTEMS:
        print(TITLES[name], f"Hit@5={aggregate[name]['hit5']}/{n}")


if __name__ == "__main__":
    evaluate()
