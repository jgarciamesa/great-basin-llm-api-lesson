---
title: "Instructor Guide"
---

**Hands-on I — Scaling Research with a Large Language Model API**

Great Basin Workshop on AI-Enabled Research and Education · University of Nevada, Reno

Monday, February 8, 2027 · 1:00–2:30 p.m. Pacific · Juanjo García Mesa, Arizona State University

[Tentative workshop program](https://sites.google.com/view/great-basin-ai-workshop/program)

Participants include researchers, educators, students, and industry attendees. Demonstrate how to run a cell as you introduce the API. Stage the [Colab notebook](https://colab.research.google.com/github/jgarciamesa/great-basin-llm-api-lesson/blob/main/episodes/data/talking_to_a_model.ipynb), the [participant handout](https://jgarciamesa.github.io/great-basin-llm-api-lesson/02_participant_handout.html), and a separate demo copy. If helpers are available, have one cover setup and another circulate during the lab.

## Run of show

| Pacific time | Activity | What to check |
| --- | --- | --- |
| 1:00–1:12 | Open Colab copies and run setup. Hand out keys privately. Trace the route from Colab Python to the ASU model and back. | Each person or pair has a running CPU notebook with Secrets configured or sample mode selected. |
| 1:12–1:27 | Make one request and read the reply, finish reason, and token counts. | Each person or pair can point to the three response fields and recognize `length`. |
| 1:27–1:47 | Run literature triage on three abstracts, review the row status, and download the CSV. | Each person or pair can trace a result to its source using the arXiv ID. |
| 1:47–1:57 | Compare two prompts for the same abstract and check a claim against the source. | Learners identify what the percentage measures and find the words that support it. |
| 1:57–2:17 | Retrieve relevant abstracts from the 12-paper corpus and use them as context for a model answer. | Each person or pair can identify the retrieved papers and check whether the answer’s cited IDs support its claims. |
| 2:17–2:25 | Review the two workflows, answer questions, and have learners download their work. | Learners can explain when they would batch-process every abstract and when they would retrieve a few for one question. |
| 2:25–2:30 | Use the buffer for recovery and closing. | Ask learners to delete the Colab secret, then deactivate the workshop keys. |

## Teach the flow

1. **Introduce the API.** Colab runs the Python client, which sends an HTTPS request to ASU Research Computing. ASU hosts the model and returns a JSON response. Show the model ID, the user message, and the output limit in the first request. Use the projected notebook and keep the Secrets pane closed.
2. **Read the first response.** Locate answer text in `choices[0].message.content`. Show how `finish_reason` can reveal an output limit, and how `usage.total_tokens` records the combined token count when reported. Check that each learner or pair can inspect a response, using sample mode if needed.
3. **Build the triage workflow.** Start with the three public abstracts. Trace one call through the loop, then explain how Python parses the requested JSON schema and writes a CSV row. Ask learners to keep the arXiv ID with the extracted result and review the row status.
4. **Compare prompts.** Hold the model and Milan air-quality abstract fixed. Ask learners to find the original words behind the reported percentage and identify what that percentage measures. A JSON schema checks the shape of the reply. Learners still need the abstract to check factual claims.
5. **Retrieve, generate, and verify.** Open the [RAG episode](https://jgarciamesa.github.io/great-basin-llm-api-lesson/simple-rag.html). In section **6. Retrieve passages and answer from them**, project the question about satellite data and what the study predicts. ChromaDB finds the three most relevant abstracts from the 12-paper corpus. Show where the retrieved abstracts enter the ASU request. Ask learners to trace a bracketed arXiv citation such as `[2405.19901v1]` to a retrieved paper and locate evidence for the claim.
6. **Wrap up and scale.** Have learners download their CSV and save their notebook copy. If time and capacity allow, run the extraction loop over all 12 abstracts to compare how a larger batch affects time and token usage.

## Manage session keys and disruptions

The instructor provides session-only API keys. Give each learner their assigned value privately, keep a private list of issued key labels, and prepare a separate demo key. If a key is exposed, deactivate it and issue a replacement privately. At the end of the session, deactivate the workshop keys in Voyager, reconcile the issued list, and ask participants to delete their Colab secret. [ASU RC keys and allowed networks](https://docs.rc.asu.edu/ai/api/keys/)

If several participants cannot start a runtime, have them pair up or follow the demo. For a gateway disruption, pause collective requests and switch to prepared responses after the first failed staggered retry or sooner if the room is waiting. Set `USE_SAMPLE_RESPONSES = True`, rerun from that cell, and skip **Install the SDK** and **Install ChromaDB**. Sample mode retrieves evidence by keyword and supplies a prepared answer for the satellite-data question. If ChromaDB installation or its first embedding-model download stalls and the ASU API is still available, use `USE_KEYWORD_RETRIEVAL = True` in section 6a to continue with live generation. If Colab itself is unavailable, project a saved response and CSV, then use the sample RAG answer and retrieved abstracts for source checks.

Use the [pre-session checklist](presession-checklist.md) for rehearsal and the [troubleshooting page](troubleshooting.md) during the lab.
