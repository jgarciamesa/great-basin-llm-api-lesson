---
title: "Compare Prompts and Verify a Claim"
teaching: 4
exercises: 6
---

:::::::::::::::::::::::::::::::::::::: questions

- What changes when a prompt asks for a quote to support the result?
- How can I verify that the model used the original source correctly?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Compare two prompts using the same abstract and model.
- Check a generated claim and supporting quote against the source text.

::::::::::::::::::::::::::::::::::::::::::::::::

## Compare two prompts

Run section 5 in the [lesson notebook][colab-notebook]. The model answers two
questions about the same paper, `2405.19901v1`, which forecasts air
pollution in Milan. Sample mode prints a prepared pair of replies.

```python
prompts = (
    "State the main result in one sentence.",
    "State the main result in one sentence and quote a short phrase from the abstract that supports it.",
)
```

The notebook uses the same abstract and model for both live requests. Look
for what the second prompt added and whether the quote supports the claim
that precedes it.

::::::::::::::::::::::::::::::::::::: exercises

### Check the Milan result

1. Find the location and percentage in both replies.
2. Find the original sentence in the abstract. What was measured, and for
   when were pollutant levels forecast?
3. Compare the quoted text to the abstract word for word. Would you use the
   model's claim as written in a literature-triage table?

:::::::::::::::::::::::: solution

The abstract reports about 30% error for next-day pollutant forecasts in the
Milan metropolitan area. The phrase to check is “a percentage error of
around 30%.” A claim that describes the reported value as prediction
accuracy changes its meaning.

:::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: callout

### Use public or synthetic inputs

Use the embedded public abstracts or synthetic text in workshop prompts.
Keep sensitive, confidential, and regulated information out of requests,
notebook text, and shared outputs.

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints

- Hold the model and source text steady while you change the prompt.
- A supporting quote makes a claim easier to check against the source.
- Verify both the quoted text and what the source actually measures.

::::::::::::::::::::::::::::::::::::::::::::::::
