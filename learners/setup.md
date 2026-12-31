---
title: Setup
---

You will run Python in Google Colab and send requests to the
[ASU Research Computing LLM gateway][rc-gateway]. Bring a laptop with a browser
and a Google account that can open and run Colab notebooks. If you use a work
or school account, check that you can start a runtime before the workshop.
See the [workshop program][workshop-program] for the session details.

## Open the notebook

1. [Open the lesson notebook in Colab][colab-notebook] and sign in to Google.
2. Choose **File → Save a copy in Drive**, then work in your copy.
3. Select **Connect** to start a standard CPU runtime.
4. Follow the notebook in order and use the play button to run each cell as
   the instructor leads you through the lesson.

You can also [download the notebook](data/talking_to_a_model.ipynb), open
[Google Colab](https://colab.research.google.com/), and choose **File → Upload
notebook**.

## Add your session key to Colab Secrets

The instructor will provide an API key for use during the session.

1. Open **Secrets** using the key icon in Colab's left sidebar.
2. Select **Add new secret** and enter `ASU_LLM_API_KEY` in **Name**.
3. Paste the key into **Value** and turn on **Notebook access** for your copy.
4. Run **Install the SDK**, then run the cell under **Read the secret and set
   up the client**.

Paste your key only into the Secrets panel. Keep the value private during
screen sharing and when you ask for help. Colab can save your code and cell
outputs with your notebook. Use the embedded public abstracts or synthetic
text in workshop prompts. [Google Colab FAQ](https://research.google.com/colaboratory/faq.html)

## Use prepared responses without a key

To practice after the session or if you cannot reach the gateway, set
`USE_SAMPLE_RESPONSES = True` in the notebook settings cell. Run from that cell
onward and skip both **Install the SDK** and **Install ChromaDB**. The notebook
uses prepared responses and searches the embedded abstracts without sending
requests to ASU. You still need a Colab runtime to execute the cells.

## Save your work

The [public research abstracts](data/research_abstracts.json) are embedded in
the notebook. When you finish the research exercise, download
`triage_table.csv` while your runtime is connected. At the end of the
session, delete the workshop key from **Secrets**. Keep your notebook copy
and CSV if you want to revisit the exercise later.
