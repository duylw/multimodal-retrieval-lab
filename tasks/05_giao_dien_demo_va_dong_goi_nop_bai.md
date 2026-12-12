# Task 05: Demo and submission package

The Streamlit demo compares two paths for the same English query:

1. Florence-2 captions searched with BM25 and query synonym expansion.
2. SigLIP 2 direct image-text retrieval.

Each result shows its rank, image ID, English dish name, and method-specific score. Expand a Florence result to inspect the generated caption; SigLIP ranks images directly and has no caption input. Compare ranks rather than raw scores because BM25 and cosine values use different scales.

Run the demo with `streamlit run app.py`. Select an example prompt or type a new English query. Run `python src/package_submission.py` to create the archive after verifying source URLs in `data/metadata.csv`.
