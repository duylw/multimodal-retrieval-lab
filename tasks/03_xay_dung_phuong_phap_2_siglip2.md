# Task 03: Direct image-text search with SigLIP 2

SigLIP 2 is the second selected retrieval method. It embeds each image once, embeds each English query at search time, and ranks images by cosine similarity in a shared image-text vector space.

The image vectors and matching IDs are stored in `embeddings/siglip2_imgs.npy` and `embeddings/image_ids.txt`. Rebuild them with:

```bash
python -m src.siglip2_search
```

The search method reads these cached image vectors and returns the top five matches. The demo and evaluation use the same English query as the BM25 methods.
