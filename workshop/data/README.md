# Dataset — research_abstracts.json

12 real, publicly-available arXiv abstracts (2 per field, 6 fields), used as the
hands-on input for the "batch-process a list → structured CSV" pattern.

- **Source:** arXiv open API (`export.arxiv.org/api/query`), fetched 2026-08-28.
- **Fields:** `field`, `title`, `abstract`, `id`. The triage CSV labels the paper ID `arxiv_id`.
- **Size:** ~1,900 words total. Start with the three-abstract batch during the live lab.

## Fields covered
Machine Learning (CS) · Biology · Materials Science · Environmental Science ·
Medicine / Health · Energy

## Provenance (arXiv IDs)
| # | Field | arXiv ID |
|---|---|---|
| 1 | Machine Learning (CS) | 2307.05639v2 |
| 2 | Machine Learning (CS) | 1901.06610v2 |
| 3 | Biology | 1711.08927v2 |
| 4 | Biology | 1801.04087v2 |
| 5 | Materials Science | 1506.09003v1 |
| 6 | Materials Science | 1711.03818v2 |
| 7 | Environmental Science | 2502.01654v1 |
| 8 | Environmental Science | 2405.19901v1 |
| 9 | Medicine / Health | 2102.06315v2 |
| 10 | Medicine / Health | 2007.09465v2 |
| 11 | Energy | 1603.01376v1 |
| 12 | Energy | 2302.12168v2 |

## Notes for the instructor
- The [lesson notebook](../../episodes/data/talking_to_a_model.ipynb) embeds the abstracts,
  so participants can run the exercise without fetching a dataset.
- For changes, use the dataset in [episodes/data](../../episodes/data/) and rebuild the notebook.
  This workshop dataset is a copy for the original package layout.
- The lab uses public abstracts. Use public or synthetic text for prompt variations.
