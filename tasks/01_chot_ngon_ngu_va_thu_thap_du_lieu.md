# Task 01: English food and drink retrieval dataset

## Goal

Test whether an overseas visitor can describe a dish or drink in English and retrieve relevant images from the 50-image collection.

## Dataset

- Keep a stable, unique `image_id` for each image.
- Store image paths, dish names, categories, and source information in `data/metadata.csv`.
- The selected methods use Florence-2-generated captions and SigLIP image embeddings.
- Store 10 English queries and relevant image IDs in `data/queries.csv`.

## Selected methods

1. Florence-2 caption generation followed by BM25 with a fixed English synonym map on the query.
2. SigLIP 2 comparing the English query directly with image embeddings.

All methods use the same queries and image IDs. Review the ground-truth labels against the images before treating metrics as final.
