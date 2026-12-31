---
title: "Troubleshooting"
---

Ask which cell a learner ran and what status or message it displayed. Keep the Secrets panel and key values off shared screens.

| Symptom | Check and recovery |
| --- | --- |
| Colab access or runtime blocked | Check Google sign-in and whether the account can use Colab. Have the learner pair up or follow the demo if they cannot start a standard CPU runtime. |
| OpenAI SDK missing | Run the **Install the SDK** cell in the connected runtime, then rerun setup. The sample path can skip SDK installation. |
| Secret missing or access denied | Check the exact name `ASU_LLM_API_KEY` and **Notebook access** on the active copy. Rerun **Read the secret and set up the client**. |
| Secret retrieval times out | Reconnect to the runtime and rerun the settings and setup cells. Try sample mode if setup is still blocked. |
| API status 401 | Ask the learner to reenter their issued key privately in **Secrets**, then rerun setup and the request. |
| API status 403 | Check the issued key's active status and allowed networks with the instructor. A hosted Colab runtime can be outside ASU networks. |
| API status 404 or 410 | Confirm the configured gateway and model. Validate a replacement model on the first request and the triage schema before changing the class setting. |
| Timeout, 429, or busy service | Pause collective requests for about a minute, then try a staggered retry. Switch to sample mode if failures persist. |
| Answer ends mid-sentence or has no text | Inspect `finish_reason`. If it is `length`, shorten the prompt or increase the output limit and retry. |
| Triage row marked for review | Inspect its status and compare with the source abstract. If an API request stopped the batch, the rows already attempted can still be exported. |
| ChromaDB installation or model download stalls | Skip the install or stop the cell, set `USE_KEYWORD_RETRIEVAL = True` in section 6a, and rerun retrieval. This fallback can still use live ASU generation. |
| RAG answer cites an unexpected paper or lacks evidence | Compare the cited IDs with the retrieved set and open the cited abstracts. Revise the question if retrieval missed the needed evidence. |
| CSV missing after reset | Rerun the required cells from setup and download the CSV from the connected runtime. |

To continue without live API access, set `USE_SAMPLE_RESPONSES = True`, rerun from settings, and skip **Install the SDK** and **Install ChromaDB**. Sample mode uses keyword retrieval and a prepared answer for the satellite-data question. If learners cannot run Colab, use the saved demo response, CSV, and sample RAG answer to discuss response fields and verify claims against the abstracts together.

[ASU RC limits and errors](https://docs.rc.asu.edu/ai/api/limits-and-errors/) · [ASU RC keys and allowed networks](https://docs.rc.asu.edu/ai/api/keys/)
