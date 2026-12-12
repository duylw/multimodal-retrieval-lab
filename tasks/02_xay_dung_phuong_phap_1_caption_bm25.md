# Task 02: Florence-2 captions with BM25 synonym expansion

This is the first selected method:

1. Florence-2 generates an English caption for each of the 50 images and stores it in `results/caption_model_full.csv`.
2. At query time, a fixed English synonym map in `src/bm25_search.py` adds common paraphrases to the visitor's query.
3. BM25 ranks the Florence captions against the expanded query and returns the top five images.

The synonym map is applied to the query, not written into the captions. The original Florence captions remain available for inspection because the model can misidentify dishes.

On the current 10-query evaluation, this method has Hit@5 8/10. This score is provisional because relevance labels are manually assigned and the query set is small.
