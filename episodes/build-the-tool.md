---
title: "Building the Research Tool"
teaching: 12
exercises: 8
---

:::::::::::::::::::::::::::::::::::::: questions

- How can one structured request turn a collection of abstracts into a table?
- How can I trace each generated row back to its source?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Send one request per abstract and extract the same three fields from each response.
- Interpret the status of a generated row.
- Download a CSV for literature triage and use the arXiv ID to find the source.

::::::::::::::::::::::::::::::::::::::::::::::::

## Load the embedded abstracts

Run section 4a in the [lesson notebook][colab-notebook]. `ABSTRACTS` holds
the full set of 12 public arXiv records. `CORE_ABSTRACTS` picks three
papers for the first batch. They cover air quality forecasting in Macau and
Milan and next-day electricity demand in Portugal.

```python
CORE_IDS = ("2502.01654v1", "2405.19901v1", "2302.12168v2")
CORE_ABSTRACTS = [record for record in ABSTRACTS if record["id"] in CORE_IDS]
```

The [dataset](data/research_abstracts.json) is embedded in the notebook, so
there is no separate file to upload.

## Request and validate structured output

Run section 4b. For each abstract, a system message describes the extraction
task, and a JSON schema specifies the fields and types. The schema below is
part of the `response_format` parameter sent to the API.

```python
OUTPUT_FIELDS = ("summary", "method", "result")
schema = {
    "type": "object",
    "properties": {field: {"type": "string"} for field in OUTPUT_FIELDS},
    "required": list(OUTPUT_FIELDS),
    "additionalProperties": False,
}
```

The notebook's `extract()` function checks that the reply is complete and
contains the expected text fields. The batch loop joins each result to the
original paper ID. Sample mode uses prepared rows and takes them through the
same JSON checks.

::::::::::::::::::::::::::::::::::::: callout

### Check the row status

`ok` means the row passed the structural checks. Verify important claims
against the abstract before using them. A `review` status marks an
incomplete result or failed request. When an API error stops the loop, you
can still export the rows already attempted.

::::::::::::::::::::::::::::::::::::::::::::::::

## Save and inspect the CSV

Run section 4c, then run **Download your CSV** or download
`triage_table.csv` from the Colab **Files** sidebar. Download it while the
runtime is connected. The `arxiv_id` column identifies the source,
`source` records the requested model or prepared sample, and `status`
records the validation result.

::::::::::::::::::::::::::::::::::::: exercises

### Inspect the batch

Pick one row and find its paper using `arxiv_id`. Which claim in the
`result` column can you confirm from the abstract?

**Optional scaling exercise.** With the instructor's go-ahead in live mode,
change the call at the bottom of
section 4b to `rows = triage(ABSTRACTS)`. Run 4b and 4c again. Compare the
number of rows and the run time with the three-paper batch. Download the
three-paper CSV first if you want to compare both files.

::::::::::::::::::::::::::::::::::::::::::::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

Have participants inspect the three-paper CSV before scaling. Stagger the
12-paper requests if needed. The later retrieval exercise uses all 12
embedded abstracts and can proceed after the three-paper CSV.

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints

- The batch loop applies the same request to each abstract.
- A JSON schema gives each response a predictable structure.
- Keep source IDs and validation status alongside generated values in the CSV.

::::::::::::::::::::::::::::::::::::::::::::::::
