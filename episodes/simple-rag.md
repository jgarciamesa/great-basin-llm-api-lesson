---
title: "A Simple RAG Example"
teaching: 12
exercises: 8
---

:::::::::::::::::::::::::::::::::::::: questions

- How does a program select source passages for a language-model request?
- How can I check an answer that cites retrieved sources?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Retrieve relevant passages from a collection of 12 research abstracts.
- Explain how embeddings and a vector database support retrieval.
- Check whether the cited abstracts support the answer.

::::::::::::::::::::::::::::::::::::::::::::::::

## Retrieve sources, then generate an answer

**Retrieval-augmented generation (RAG)** combines two operations. The program
retrieves passages relevant to a question, then includes those passages in a
prompt so the model can answer from them.

Open **6. Retrieve passages and answer from them** in the
[lesson notebook][colab-notebook]. Run section 4a first so that `ABSTRACTS`
contains all 12 papers. Retrieval reads that collection directly, so you can
run this exercise after the three-paper CSV.

## 6a. Retrieve relevant abstracts

In live mode, start with **Install ChromaDB**. The notebook uses
[ChromaDB](https://www.trychroma.com) to keep the papers in a vector database
in your Colab runtime. On the first run, it downloads an embedding model.
An **embedding** represents a piece of text as numbers, allowing the database
to compare the meaning of questions and abstracts.

The notebook asks which paper uses satellite data and what it tries to
predict. In the vector search, ChromaDB looks for the three abstracts whose
embeddings are closest to the question's embedding.

```python
QUESTION = "Which of these papers uses satellite data, and what is it trying to predict?"
collection.query(query_texts=[QUESTION], n_results=3)
```

Skip **Install ChromaDB** if you use prepared responses. In live mode, you
can also skip that install and set `USE_KEYWORD_RETRIEVAL = True` if the
installation or embedding download stalls. Keyword retrieval ranks the
same abstracts by word matches and gives common words less weight.

## 6b. Generate an answer using the retrieved evidence

In live mode, the notebook sends one request containing the question and
retrieved passages. In sample mode, it shows a prepared reply for the
workshop question. Look for bracketed arXiv IDs such as `[2405.19901v1]` in
the answer. Each ID identifies the abstract that the reply cites.

```python
passages = "\n\n".join(
    f"[{record['id']}] {record['title']}\n{record['abstract']}"
    for record in retrieved
)
```

## 6c. Check the cited abstracts

Run the check cell to read the cited abstracts. Find the source text for
each claim in the answer.

::::::::::::::::::::::::::::::::::::: callout

### Read the source IDs

An arXiv ID identifies the paper even when it appears in a different
position in the retrieval results. Check that a cited paper is among the
retrieved passages and that its abstract supports the claim.

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: exercises

### Check the satellite answer

1. Locate the cited abstract and record its arXiv ID.
2. Check which satellite the authors used and what the models forecast.
3. In live mode, try changing `QUESTION` to ask which paper investigates
   day-ahead electricity demand. Rerun retrieval, generation, and
   the citation check. In sample mode, compare the relevance of the retrieved
   abstracts to the original question.

:::::::::::::::::::::::: solution

The Milan air-quality paper, `2405.19901v1`, uses Sentinel-5P satellite
observations alongside other inputs to forecast next-day levels of five
major pollutants. A citation is useful when its abstract supports that
description.

:::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

Have learners identify the likely source before generating an answer. If the
embedding download stalls, continue with keyword retrieval. If the ASU
gateway remains unavailable, use sample mode and inspect the same citation.

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints

- Retrieval chooses passages to include as evidence in the prompt.
- Vector search compares embeddings of the question and candidate passages.
- Verify generated claims against the abstracts identified by the citations.

::::::::::::::::::::::::::::::::::::::::::::::::
