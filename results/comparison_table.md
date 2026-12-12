# English food and drink retrieval evaluation

## Hypothesis

An overseas visitor can describe a dish or drink in English and retrieve a relevant image. We compare Florence-2 captions searched with BM25 and a fixed English synonym map against direct SigLIP 2 image-text search.

Both methods use the same queries and image IDs. The labels are manually assigned and should be independently reviewed.

| ID | English query | Relevant image IDs | Florence-2 BM25 + synonyms | SigLIP 2 |
|---|---|---|---|---|
| Q01 | A green-colored drink | 028, 030, 032 | 032, 049, 031, 024, 027 (✓) | 032, 030, 024, 031, 028 (✓) |
| Q02 | A meat-filled sandwich or burger in bread | 002, 037, 042 | 037, 004, 042, 020, 006 (✓) | 037, 002, 042, 049, 004 (✓) |
| Q03 | A hot bowl of noodles or pho | 004, 045 | 045, 004, 042, 005, 002 (✓) | 004, 045, 015, 003, 013 (✓) |
| Q04 | A light stuffed bitter melon soup | 009 | 042, 005, 038, 041, 050 (✗) | 009, 013, 008, 004, 020 (✓) |
| Q05 | Crispy fried fast food | 038, 039, 040, 041, 043, 050 | 041, 039, 040, 047, 008 (✓) | 039, 040, 041, 037, 018 (✓) |
| Q06 | A cold refreshing drink | 021, 022, 023, 024, 025, 026, 028, 029, 030, 033, 034, 035 | 033, 024, 027, 035, 034 (✓) | 035, 024, 033, 034, 029 (✓) |
| Q07 | A cup of coffee | 021, 027 | 027, 030, 021, 032, 046 (✓) | 027, 021, 025, 030, 035 (✓) |
| Q08 | A dish or snack with no visible meat | 011, 017, 038, 041, 043, 046, 050 | 004, 027, 006, 018, 008 (✗) | 013, 047, 007, 009, 008 (✗) |
| Q09 | Vietnamese rice cakes or rolls served with fish sauce | 003, 008, 013, 014, 018 | 003, 009, 002, 014, 013 (✓) | 013, 008, 014, 003, 007 (✓) |
| Q10 | Milk tea with black tapioca pearls | 025 | 025, 035, 034, 029, 033 (✓) | 025, 032, 030, 031, 026 (✓) |

## Summary

- Florence-2 captions · BM25 + synonyms: Hit@5 8/10 (80.0%).
- SigLIP 2 · direct image-text: Hit@5 9/10 (90.0%).

The synonym map is fixed in `src/bm25_search.py`. Results are preliminary because there are only 10 queries and relevance labels were assigned manually.

## Case xử lý chưa tốt: Q08

Query ‘A dish or snack with no visible meat’ has relevant IDs 011, 017, 038, 041, 043, 046, and 050. Neither method returns a relevant image in its top 5. Florence-2 + BM25 ranks beef pho (004) first, while SigLIP 2 ranks pork-filled rice rolls (013) first. The wording is a negation: BM25 still matches food and meat-related caption terms without modeling ‘no’, and SigLIP 2 also does not reliably enforce the absence of visible meat. This is one observed failure on the current small query set.
