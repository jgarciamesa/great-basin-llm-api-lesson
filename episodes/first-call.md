---
title: "Your First Call"
teaching: 10
exercises: 5
---

:::::::::::::::::::::::::::::::::::::: questions

- How does the notebook use a key stored in Colab Secrets?
- Where in the response do I find the answer and see why generation ended?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Connect a Colab notebook to the ASU gateway using a session key.
- Make a first call with the OpenAI Python SDK or follow the prepared response.
- Find the answer, finish reason, and token count in the response.

::::::::::::::::::::::::::::::::::::::::::::::::

## Set up the client

Open the [lesson notebook][colab-notebook] and follow the
[setup instructions](../learners/setup.md). The instructor will provide an API key
for use during the session. Add the key in Colab **Secrets** under
`ASU_LLM_API_KEY`, then enable **Notebook access** for your copy.

In section 1, run **Install the SDK**, then **Read the secret and set up the
client**. The setup cell uses `userdata.get("ASU_LLM_API_KEY")` to read the
value privately, and passes that value to `OpenAI` along with the ASU base
URL. Keep the key in the Secrets panel.

If you are using prepared responses, set `USE_SAMPLE_RESPONSES = True` in the
settings cell, skip **Install the SDK**, and run the remaining setup cell.

## Make one request

Run section 2 in the notebook. In live mode, the following lines build a
message and call the model specified by `MODEL`. The notebook's `ask()`
helper uses `client.chat.completions.create()` to send the request and
displays a short message if it fails.

```python
messages = [{"role": "user", "content": "Explain what an API is in one sentence."}]
response = ask(
    model=MODEL,
    messages=messages,
    reasoning_effort="none",
    max_completion_tokens=128,
)
response_data = response.model_dump()
```

Sample mode supplies a prepared response in the same shape for the next step.
It uses the model label `workshop-sample` and makes no API request.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

Check whether each learner or pair has received text in live mode or can
identify the prepared reply in sample mode. If calls stall, have learners
continue with sample mode and keep teaching from the same notebook.

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

## Read the response

Run section 3 to print the response. The SDK's `model_dump()` method converts
the completion object to a Python dictionary. Here is a compact example in
JSON form.

```json
{
  "model": "workshop-sample",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "An API is a way for one program to request data or actions from another."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {"prompt_tokens": 18, "completion_tokens": 17, "total_tokens": 35}
}
```

| Field | What it tells you |
| --- | --- |
| `choices[0].message.content` | The text of the first answer. |
| `choices[0].finish_reason` | Why generation ended. A value of `length` means the output hit its limit. |
| `usage.total_tokens` | The combined input and output token count, when reported. |

::::::::::::::::::::::::::::::::::::: exercises

### Inspect your first response

Locate the answer text, finish reason, and token count. If the answer ended
mid-sentence, which field would you check first?

:::::::::::::::::::::::: solution

Check `choices[0].finish_reason`. If the value is `length`, the request
reached its output limit. Shorten the requested answer or raise the
`max_completion_tokens` value before trying again.

:::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: callout

### If your first call stalls

If Colab cannot find the secret, check the exact name and Notebook access in
your active copy. For an API status or connection error, use the
[reference page](../learners/reference.md) or ask the instructor. You can
switch to prepared responses without changing notebooks.

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints

- The notebook reads the session key from Colab Secrets when it creates the client.
- The SDK sends the model ID and messages to the ASU gateway.
- Check `message.content` for the answer and `finish_reason` for signs of truncation.

::::::::::::::::::::::::::::::::::::::::::::::::
