---
title: "Participant Handout"
---

Great Basin Workshop on AI-Enabled Research and Education · University of Nevada, Reno

Monday, February 8, 2027 · 1:00–2:30 p.m. Pacific

[Tentative workshop program](https://sites.google.com/view/great-basin-ai-workshop/program)

You’ll use Python in Google Colab to call a language model hosted by ASU Research Computing. By the end of the session, you’ll have a CSV of three public arXiv abstracts and an answer grounded in a set of retrieved abstracts.

## 1. Set up Colab

Bring a laptop with a browser and a Google account that can open [Google Colab](https://colab.research.google.com/). If you use a work or school account, check before the workshop that it can open and run a notebook.

1. Open the [lesson notebook in Colab](https://colab.research.google.com/github/jgarciamesa/great-basin-llm-api-lesson/blob/main/episodes/data/talking_to_a_model.ipynb) and choose **File → Save a copy in Drive**. If you prefer to upload it, [download the notebook](https://jgarciamesa.github.io/great-basin-llm-api-lesson/data/talking_to_a_model.ipynb) and choose **File → Upload notebook** in Colab.
2. The instructor will provide an API key for use during this session only.
3. Open **Secrets** (the key icon in the left sidebar). Add a secret named `ASU_LLM_API_KEY`, paste your key into **Value**, and enable **Notebook access** for your copy. Paste the key only into the Secrets panel.
4. Select **Connect** to start a standard CPU runtime. Use the play button beside each cell and run the cells in order. For live requests, run **Install the SDK**, then the cell under **Read the secret and set up the client**.

Keep the key private during screen sharing and when getting help. Use the embedded public abstracts or synthetic text for prompts. Colab can save notebook text and outputs with your Drive copy. [Google Colab FAQ](https://research.google.com/colaboratory/faq.html)

## 2–3. Make a first call and read the response

Run **Make your first API call**, then **Read the response**. In the request, find the model ID, the message, and the output token limit. In the response, find these fields.

| Field | What to look for |
| --- | --- |
| `choices[0].message.content` | The model’s answer. |
| `choices[0].finish_reason` | Why generation ended. A value of `length` means it reached the output limit. |
| `usage.total_tokens` | The combined token count for the request and reply, when reported. |

If an answer ends mid-sentence, which field would you check first?

## 4. Build a literature-triage table

Run sections **4a–4c**. The loop sends one abstract at a time, asks for a summary, method, and result, and saves the resulting rows to `triage_table.csv`. Use the **Download your CSV** cell or download the file from Colab’s **Files** sidebar while your runtime is still connected.

Look at the `status` column and use `arxiv_id` to find the source. Pick an `ok` row and verify one claim against the abstract. If the batch stopped at an API error, you can export the rows attempted or rerun with prepared samples.

## 5. Compare prompts and check a claim

Run **Compare two prompts and verify a claim**. Both prompts use the same Milan air-quality abstract, and the second requests a supporting quote. Find the reported percentage in the abstract and check what it measures. Does each reply describe it accurately? Can you locate the quoted words in the source?

## 6. Retrieve passages and answer from them

In live mode, run **Install ChromaDB**, then run the retrieval-augmented generation (RAG) cells. ChromaDB downloads its embedding model on first use and retrieves three related abstracts from the 12-paper corpus. Use the workshop question “Which of these papers uses satellite data, and what is it trying to predict?” Read the retrieved titles and IDs before inspecting the model's answer. Find its bracketed citations, such as `[2405.19901v1]`, in the retrieved set and check which words support the answer. If the ChromaDB step stalls, enable `USE_KEYWORD_RETRIEVAL = True` in section 6a and continue with the live API answer. [Retrieval-augmented generation episode](https://jgarciamesa.github.io/great-basin-llm-api-lesson/simple-rag.html)

## If you get stuck or return after the workshop

Set `USE_SAMPLE_RESPONSES = True` in the settings cell and rerun from there, skipping **Install the SDK** and **Install ChromaDB**. You can read the response, build a three-row CSV, compare two prepared replies, and verify the prepared answer to the satellite-data question against the keyword retrieval results without a key. You still need a Colab runtime to execute the cells.

If the instructor opens the scaling exercise, follow the notebook’s directions to run extraction over all 12 abstracts.

Before you leave, download your CSV, save your notebook if you want to keep your edits, and delete the session key from Colab **Secrets**.
