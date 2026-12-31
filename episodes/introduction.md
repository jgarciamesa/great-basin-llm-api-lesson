---
title: "Introduction: What Is an LLM API?"
teaching: 15
exercises: 0
---

:::::::::::::::::::::::::::::::::::::: questions

- What happens when your Colab notebook sends a message to a language model?
- What information does an API request need?

::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: objectives

- Describe how the Colab notebook and the ASU service work together.
- Identify the model, messages, and options in a request.
- Locate the answer text in a response.

::::::::::::::::::::::::::::::::::::::::::::::::

## You are a client talking to a service

Your Python code runs in Google Colab. It sends a request over HTTPS to the
ASU Research Computing LLM gateway, which passes the request to the chosen
model and returns a response. Your notebook is the *client*, and the gateway
is the *service*.

The gateway uses an OpenAI-compatible request format. We use the standard
[`openai` Python SDK][openai-sdk] with the
[ASU gateway base URL][rc-gateway]. The instructor will provide an API key
for use during the session. Use the [Colab notebook][colab-notebook] to
follow along.

## Anatomy of a request

The SDK sends a JSON document to `POST /v1/chat/completions`. The notebook's
first request uses the same fields as this example.

```json
{
  "model": "gemma4-31b-it",
  "messages": [
    {"role": "user", "content": "Explain what an API is in one sentence."}
  ],
  "max_completion_tokens": 128
}
```

Choose the `model` to answer, include the `messages` for the request, and set
options such as `max_completion_tokens` to limit the reply. The SDK sends the
key in the authorization header for a live request.

The response arrives as JSON. The SDK turns it into a Python object so your
notebook can read the answer at `choices[0].message.content`.

### The message roles

- `system` gives instructions that guide the response.
- `user` provides the question or input.
- `assistant` identifies the model's reply.

Later, you will combine a system message with a JSON schema to extract the
same fields from each public research abstract.

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: instructor

Show the path from a notebook cell to the gateway, then back to the notebook.
Ask participants to identify the model ID, the user's message, and the token
limit in the example.

::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

::::::::::::::::::::::::::::::::::::: keypoints

- Python in Colab sends requests to the ASU gateway over HTTPS.
- Each request identifies a model and provides messages with roles and text.
- The response stores the answer at `choices[0].message.content`.

::::::::::::::::::::::::::::::::::::::::::::::::
