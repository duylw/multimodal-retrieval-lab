# Task 04: Evaluate the two selected methods

Run `src/evaluate.py` on all English queries and compare:

1. Florence-2 captions with BM25 synonym expansion.
2. Direct SigLIP 2 image-text search.

Both methods use the same English queries and manually assigned image IDs. The script writes top-five results to `results/results.json` and Hit@5 to `results/comparison_table.md`.

Current provisional results: Florence-2 BM25 with synonyms 8/10 Hit@5; SigLIP 2 9/10 Hit@5. Inspect the images and labels before presenting these scores as final.
