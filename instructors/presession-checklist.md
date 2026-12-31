---
title: "Pre-Session Checklist"
---

Use this checklist for the Great Basin workshop session on February 8, 2027, from 1:00 to 2:30 p.m. Pacific. [Tentative workshop program](https://sites.google.com/view/great-basin-ai-workshop/program)

## Several days ahead

- [ ] Share the published [lesson site](https://jgarciamesa.github.io/great-basin-llm-api-lesson/) and [Colab notebook](https://colab.research.google.com/github/jgarciamesa/great-basin-llm-api-lesson/blob/main/episodes/data/talking_to_a_model.ipynb). Ask learners to confirm they can open Colab and start a CPU runtime using their planned Google account.
- [ ] Check both the public Colab link and the notebook download from a non-owner account. Keep the downloadable notebook, a demo CSV, the sample prompt replies, and a sample RAG answer with its retrieved abstracts available locally.
- [ ] Confirm the headcount, Wi-Fi details, help channel, and pairing plan with the organizers. Confirm with ASU Research Computing that the workshop credentials cover attendees outside ASU. [Voyager account guidance](https://docs.rc.asu.edu/voyager-accounts/)
- [ ] Rehearse the private handoff for the instructor-provided keys. Keep a separate demo key and a private list of issued key labels.

## Rehearse the exact release

- [ ] Start from a fresh Colab copy and standard CPU runtime. Add `ASU_LLM_API_KEY` to **Secrets** and enable **Notebook access**.
- [ ] Run the live path. Confirm the selected `gemma4-31b-it` model returns readable text, supports the triage schema, writes three rows to `triage_table.csv`, answers both prompts, and returns a RAG answer citing the retrieved abstracts. Record the model ID and timing. Test any replacement model against the request and schema before announcing it. [ASU RC chat completions reference](https://docs.rc.asu.edu/ai/api/chat/)
- [ ] Verify a workshop-style key works from hosted Colab. Requests originate in Colab's cloud runtime. ASU-only network restrictions can reject them even when a learner's laptop joins the ASU VPN. [ASU RC keys and allowed networks](https://docs.rc.asu.edu/ai/api/keys/)
- [ ] Rehearse both RAG paths. On a fresh runtime, run **Install ChromaDB** and time the first use, which downloads the embedding model. Verify that the satellite-data question retrieves three abstracts with the Milan paper `2405.19901v1` among them. Check that the answer cites retrieved IDs in brackets and that the abstract supports its claim. Try `USE_KEYWORD_RETRIEVAL = True` in section 6a and confirm that the keyword fallback can still support a live ASU answer.
- [ ] Use a few separate workshop keys and Colab runtimes to rehearse concurrent calls. Each notebook makes seven chat API calls in the core flow before reruns, including one to generate the RAG answer. Agree on how to stagger requests if the rehearsal shows queuing. [ASU RC limits and errors](https://docs.rc.asu.edu/ai/api/limits-and-errors/)
- [ ] In a fresh copy, set `USE_SAMPLE_RESPONSES = True` and skip **Install the SDK** and **Install ChromaDB**. Check that the sample path produces three CSV rows, two replies to compare, three keyword-retrieved abstracts, and a prepared answer to verify.

## Day of and wrap-up

- [ ] Open a separate demo copy, test the first call on venue Wi-Fi, and keep the Secrets pane closed on the display.
- [ ] Walk helpers through the [run of show](instructor-guide.md) and [troubleshooting](troubleshooting.md), including when to switch to sample mode.
- [ ] At close, ask learners to download their CSV and delete the session secret. Deactivate the workshop keys in Voyager, including the demo key if issued for the session, and reconcile the issued list. [ASU RC keys and allowed networks](https://docs.rc.asu.edu/ai/api/keys/)
