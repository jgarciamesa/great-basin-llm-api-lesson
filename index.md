---
site: sandpaper::sandpaper_site
---

# Scaling Research with a Large Language Model API

**Great Basin Workshop on AI-Enabled Research and Education** · University of Nevada, Reno

The [tentative workshop program][workshop-program] lists this hands-on session
for Monday, February 8, 2027, from 1:00 to 2:30 p.m. Pacific.

[Open the notebook in Google Colab][colab-notebook] or
[download the notebook](data/talking_to_a_model.ipynb). Follow [Setup](learners/setup.md)
to make a notebook copy, connect to a CPU runtime, and add the
instructor-provided session key to Colab Secrets.

You will call a language model hosted by ASU Research Computing, turn three
public abstracts into a CSV, and verify a model claim against the source.
Then you will retrieve relevant abstracts from a 12-paper corpus and use
them to answer a question with citations.

## Workshop sequence

1. [Introduction](episodes/introduction.md). Identify the API client, service, and request.
2. [Your first call](episodes/first-call.md). Send a request and inspect the reply and token count.
3. [Build the research tool](episodes/build-the-tool.md). Generate structured rows and export a CSV.
4. [Compare prompts and verify a claim](episodes/experiments.md). Check a model reply against the abstract.
5. [Retrieval-augmented generation](episodes/simple-rag.md). Retrieve evidence, ask a grounded question, and verify citations.

If live service is unavailable or you return after the workshop, follow the
notebook's instructions for prepared responses and keyword retrieval. For
definitions and quick fixes, see the [Reference](learners/reference.md).
