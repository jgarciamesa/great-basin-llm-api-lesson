# Dataset — research_abstracts.json

12 real, publicly-available arXiv abstracts (2 per field, 6 fields), used as the
hands-on input for the "batch-process a list → structured CSV" pattern.

- **Source:** arXiv open API (`export.arxiv.org/api/query`), fetched 2026-08-28.
- **Fields:** `field`, `title`, `abstract`, `id`. The exported CSV calls the ID column `arxiv_id`.
- **Workshop use:** Three abstracts in the live CSV exercise and all 12 in the retrieval corpus.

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

## Update the embedded data

The canonical dataset is embedded in `talking_to_a_model.ipynb`. If you change
the dataset, update the selected IDs and prepared examples as needed in
`_gen_talking_to_a_model.py`, then run `python3 workshop/_gen_notebook.py` from
the repository root to refresh both notebook copies. Keep the workshop kit's
dataset mirror consistent if you distribute it separately.
