---
title: Reference
---

## Glossary

**API**
: Application Programming Interface. An agreed way for one program to request
  work or data from another. This workshop uses a web API that exchanges JSON.

**Client**
: The program that sends the request and reads the response. Your Python code
  in Colab is the client.

**Service**
: The system that receives the request and carries out the work. The ASU
  Research Computing LLM gateway handles your request and returns the model's
  response.

**Endpoint**
: The URL to which a request is sent. The SDK uses
  `https://openai.rc.asu.edu/v1` as its base URL and sends the workshop
  requests to `POST /v1/chat/completions`.

**OpenAI-compatible**
: Uses the OpenAI API format for supported operations. The standard
  `openai` Python SDK can call the ASU gateway using its base URL and key.

**API key**
: A private value that authenticates requests to the gateway. The instructor
  provides an API key for use during the session.

**Colab Secrets**
: Colab's key icon opens this panel. Store the session key under
  `ASU_LLM_API_KEY` and grant your notebook access. The notebook calls
  `google.colab.userdata.get()` to retrieve it when it creates the client.

**Model**
: The specific language model that answers. The notebook uses a model ID in
  the `MODEL` settings variable. Use the ID announced by the instructor.

**Messages**
: The input to a chat completion, expressed as a list of `role` and
  `content` pairs.

**Role**
: Identifies the source of a message. `system` gives instructions, `user`
  supplies the request or input, and `assistant` marks the reply.

**`choices[0].message.content`**
: The text of the first answer in the response.

**`choices[0].finish_reason`**
: Why generation ended. A value of `length` means it reached the output
  limit, so the answer may be incomplete.

**`usage.total_tokens`**
: The combined token count for the input and output when usage is reported.
  A token is a unit of text processed by the model.

**Temperature**
: A setting that adjusts how much outputs tend to vary. Lower values reduce
  variation.

**Structured output**
: A response with a specified structure. The batch exercise uses a JSON
  schema to request `summary`, `method`, and `result` as text fields.
  Check each claim against the source abstract before using it.

**Batch processing**
: Running the same operation on a collection of inputs. Here, one request per
  abstract produces rows for a CSV.

**Retrieval-augmented generation (RAG)**
: Retrieving relevant passages and including them in the prompt so the model
  can use those passages to answer.

**Embedding**
: A numerical representation of text. Similar meanings tend to have similar
  embeddings.

**Vector database**
: A store that can retrieve content by comparing embeddings. The RAG episode
  uses [ChromaDB](https://www.trychroma.com) in Colab.

## Quick troubleshooting

| You see | What to try |
| --- | --- |
| The setup cell says the secret is missing or access is denied | Open **Secrets**. Check the exact name `ASU_LLM_API_KEY` and enable **Notebook access** for your current notebook. Rerun the client setup cell. |
| Colab Secrets timed out | Reconnect to the runtime and rerun the client setup cell. |
| API status `401` or `403` | Check that you pasted the session key into the Secrets **Value** field. Keep the value private when asking the instructor for help. |
| API status `404` or `410` | Ask the instructor to confirm the model ID in `MODEL` and the endpoint. A `410` may indicate the model has been retired. |
| API status `429` or `503`, or a timeout | Pause for a minute before retrying. If the problem continues, set `USE_SAMPLE_RESPONSES = True` and rerun from the settings cell, skipping **Install the SDK** and **Install ChromaDB**. |
| The `openai` package is missing | Run **Install the SDK** in the active Colab runtime before the client setup cell. |
| A variable or CSV file is missing after a reset | Rerun the cells in order. When your CSV is available, download it while Colab is connected. |
| The row status begins with `review` | Read the status and check the source abstract. If an API error ended the batch, you can export the rows already attempted. |

## Further reading

- [ASU Research Computing API guide][rc-api-docs]
- [OpenAI Python SDK][openai-sdk]
- [Google Colab FAQ](https://research.google.com/colaboratory/faq.html)
- [Open the lesson notebook in Colab][colab-notebook]

## Data source

The workshop uses [public arXiv abstracts](data/research_abstracts.json).
The dataset includes the arXiv ID for each paper.
