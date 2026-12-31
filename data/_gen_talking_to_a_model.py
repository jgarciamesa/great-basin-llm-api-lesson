"""Build the Great Basin Colab notebook from the workshop's existing dataset."""

import ast
import json
from pathlib import Path

import nbformat as nbf


HERE = Path(__file__).resolve().parent
abstracts = json.loads((HERE / "research_abstracts.json").read_text(encoding="utf-8"))
cells = []


def markdown(cell_id, source):
    cells.append(nbf.v4.new_markdown_cell(source.strip(), id=cell_id))


def code(cell_id, source):
    source = source.strip()
    if not source.startswith("%pip "):
        ast.parse(source)
    cells.append(nbf.v4.new_code_cell(source, id=cell_id))


markdown("intro", """
# Scaling Research with a Large Language Model API

**Great Basin Workshop on AI-Enabled Research and Education · February 8, 2027**

Send a request to a language model, turn public research abstracts into a
literature-triage CSV, and retrieve sources for a question. Python runs in a
standard CPU runtime in Google Colab. The chat model runs at ASU Research
Computing and responds over HTTPS through its OpenAI-compatible API.

## 1. Set up Colab

1. Sign in to Google and choose **File → Save a copy in Drive** if you opened a
   shared notebook. Use your copy for the rest of the session.
2. The instructor will provide an API key for use during this session only.
3. Open **Secrets** (the key icon in Colab's left sidebar). Add a secret named
   `ASU_LLM_API_KEY`. Paste your key into **Value**, then enable **Notebook access**
   for this notebook. Paste the key only in the Secrets panel and keep it private.
4. Connect to a standard CPU runtime. Use the play button to run each cell in
   order as the instructor leads you through the lesson.

Use the embedded public abstracts or synthetic text for workshop prompts.
Notebook text and outputs can be saved in Drive and included when you share it.

### Work with sample responses

If you cannot reach the API or are revisiting the lesson after the session,
set `USE_SAMPLE_RESPONSES = True` below, then run the cells in order, skipping
**Install the SDK** and **Install ChromaDB**. This path uses prepared model
responses and runs keyword retrieval without extra packages. A Colab runtime
is still needed to run the cells online.
""")

code("settings", '''
USE_SAMPLE_RESPONSES = False
MODEL = "gemma4-31b-it"  # Use the model announced by the instructor.
''')

markdown("install-notes", """
### Install the SDK

Run this cell for live API calls. Skip it in sample mode.
""")

code("install-sdk", '%pip -q install "openai==2.54.0"')

markdown("connect-notes", """
### Read the secret and set up the client

`userdata.get()` reads the key from Colab Secrets. The SDK uses the key to
authenticate requests to the ASU gateway. This cell sets up the client. The
next section checks whether the gateway accepts your key.
""")

code("connect", '''
BASE_URL = "https://openai.rc.asu.edu/v1"
client = None

if USE_SAMPLE_RESPONSES:
    print("Sample mode: using prepared responses without making API requests.")
else:
    from google.colab import userdata
    from openai import APIConnectionError, APIStatusError, OpenAI

    def connect():
        try:
            api_key = (userdata.get("ASU_LLM_API_KEY") or "").strip()
        except userdata.SecretNotFoundError:
            raise RuntimeError("Add ASU_LLM_API_KEY in Colab Secrets, then rerun this cell.") from None
        except userdata.NotebookAccessError:
            raise RuntimeError("Enable Notebook access for ASU_LLM_API_KEY, then rerun this cell.") from None
        except userdata.TimeoutException:
            raise RuntimeError("Colab Secrets timed out. Reconnect to the runtime and rerun this cell.") from None

        if not api_key:
            raise RuntimeError("Enter your session key in the ASU_LLM_API_KEY Value field.")
        return OpenAI(base_url=BASE_URL, api_key=api_key, timeout=30, max_retries=0)

    client = connect()
    print(f"Secret loaded. Ready to try {MODEL}.")


def ask(**request):
    """Send a live request and surface a short, classroom-safe error message."""
    if client is None:
        raise RuntimeError("Run the client setup cell before making live requests.")
    try:
        return client.chat.completions.create(**request)
    except APIConnectionError:
        raise RuntimeError("Could not reach the API in time. Ask the instructor or try sample mode.") from None
    except APIStatusError as error:
        status = error.status_code
        hints = {
            400: "Check the request and model settings with the instructor.",
            401: "Check your session key in Colab Secrets, then rerun setup.",
            403: "Ask the instructor to check whether your key can be used from Colab.",
            404: "Ask the instructor to confirm the model ID and API endpoint.",
            410: "This model has retired. Ask the instructor for the current model ID.",
            429: "Wait a minute before retrying. Use sample mode if the issue persists.",
            503: "The service is busy. Ask the instructor or try sample mode.",
        }
        raise RuntimeError(f"API status {status}. {hints.get(status, 'Ask the instructor or try sample mode.')}") from None
''')

markdown("first-notes", """
## 2. Make your first API call

The SDK sends a JSON request to `POST /v1/chat/completions` and adds the key in
the Authorization header. Find the model ID and message in the Python below.
`role` identifies who is speaking and `content` holds the text. We set a small
output budget with `max_completion_tokens`.
""")

code("first-call", '''
messages = [{"role": "user", "content": "Explain what an API is in one sentence."}]

if USE_SAMPLE_RESPONSES:
    response_data = {
        "id": "sample-workshop-response",
        "object": "chat.completion",
        "model": "workshop-sample",
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "An API is a way for one program to request data or actions from another.",
            },
            "finish_reason": "stop",
        }],
        "usage": {"prompt_tokens": 18, "completion_tokens": 17, "total_tokens": 35},
    }
else:
    response = ask(model=MODEL, messages=messages, reasoning_effort="none", max_completion_tokens=128)
    response_data = response.model_dump()

if not response_data["choices"]:
    raise RuntimeError("The API returned no answer choices. Ask the instructor or use sample mode.")

choice = response_data["choices"][0]
print(choice["message"]["content"] or "No answer text. Inspect the finish reason below.")
''')

markdown("read-notes", """
## 3. Read the response

The SDK turns the response into a Python object. `model_dump()` above turns it
into a dictionary that mirrors the JSON. Three fields are especially useful:

- `choices[0].message.content` holds the answer.
- `choices[0].finish_reason` says why generation ended. `length` means it hit
  the output limit. `stop` means the model finished or reached a stop sequence.
- `usage.total_tokens` counts the tokens in the request and reply when usage
  is reported. It helps estimate how large a batch will be.

Find each field in the printed response. Which one would you check first if
an answer ended mid-sentence?
""")

code("read-response", '''
import json

print(json.dumps(response_data, indent=2))
usage = response_data.get("usage") or {}
print("\\nFinish reason:", choice["finish_reason"])
print("Total tokens:", usage.get("total_tokens", "unavailable"))
''')

markdown("triage-notes", """
## 4. Build a literature-triage table

We will ask the same question about three public arXiv abstracts on air quality
and energy forecasting. Each request includes one abstract. We save the paper
ID alongside the model's summary, method, and result so we can verify the row
against the source.

### 4a. Load the embedded abstracts

The core exercise uses three of the 12 abstracts from the original lesson.
The full dataset is already embedded, with no download required.
""")

code("load-data", f'''
ABSTRACTS = {json.dumps(abstracts, indent=4, ensure_ascii=False)}
CORE_IDS = ("2502.01654v1", "2405.19901v1", "2302.12168v2")
CORE_ABSTRACTS = [record for record in ABSTRACTS if record["id"] in CORE_IDS]

for record in CORE_ABSTRACTS:
    print(record["id"], record["title"])
''')

markdown("batch-notes", """
### 4b. Request and validate structured output

A JSON schema specifies the three text fields the API should return. Python
parses the JSON and checks the fields before adding a row. A valid row can
still contain an unsupported claim, so we will compare the result with the
source in the next section.
""")

code("batch", '''
OUTPUT_FIELDS = ("summary", "method", "result")
RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "abstract_triage",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {field: {"type": "string"} for field in OUTPUT_FIELDS},
            "required": list(OUTPUT_FIELDS),
            "additionalProperties": False,
        },
    },
}

SAMPLE_ROWS = {
    "2502.01654v1": {
        "summary": "The study forecasts air pollutant levels in Macau using weather and monitoring data.",
        "method": "LSTM recurrent neural networks with transfer learning",
        "result": "Transfer learning improved prediction accuracy and reduced training time versus random initialization.",
    },
    "2405.19901v1": {
        "summary": "The study forecasts next-day levels of five pollutants in the Milan area.",
        "method": "Machine learning with satellite, weather, and topographic data",
        "result": "The models achieved about 30% error in experiments in the Milan area.",
    },
    "2302.12168v2": {
        "summary": "The study compares deep learning models for next-day electricity demand in Portugal.",
        "method": "Comparison of five model architectures and calendar and weather predictors",
        "result": "N-BEATS performed best among the models evaluated in the study.",
    },
}


def extract(record):
    if USE_SAMPLE_RESPONSES:
        text = json.dumps(SAMPLE_ROWS[record["id"]])
    else:
        messages = [
            {"role": "system", "content": (
                "Extract a one-sentence summary, the main method, and the key result. "
                "Use only the abstract. Keep fields short. If a detail is missing, write 'not stated'."
            )},
            {"role": "user", "content": f"Abstract:\\n{record['abstract']}"},
        ]
        completion = ask(
            model=MODEL, messages=messages, response_format=RESPONSE_FORMAT,
            temperature=0, reasoning_effort="none", max_completion_tokens=320,
        )
        if not completion.choices or completion.choices[0].finish_reason != "stop":
            raise ValueError("The model did not finish the response.")
        text = completion.choices[0].message.content
        if not text:
            raise ValueError("The model returned no answer text.")

    fields = json.loads(text)
    if not isinstance(fields, dict) or set(fields) != set(OUTPUT_FIELDS):
        raise ValueError("The response did not have the expected JSON fields.")
    if any(not isinstance(value, str) or not value.strip() for value in fields.values()):
        raise ValueError("Each JSON field must contain nonempty text.")
    return fields


def triage(records):
    rows = []
    for record in records:
        row = {
            "field": record["field"], "title": record["title"], "arxiv_id": record["id"],
            "source": "prepared sample" if USE_SAMPLE_RESPONSES else MODEL,
            **dict.fromkeys(OUTPUT_FIELDS, ""),
        }
        rows.append(row)
        try:
            row.update(extract(record), status="ok")
        except ValueError:
            row["status"] = "review: incomplete or invalid response"
        except RuntimeError as error:
            row["status"] = "review: API request failed"
            print(f"{record['id']}: {error} Batch stopped. You can still export the rows attempted.")
            break
        print(f"{record['id']}: {row['status']}")
    return rows


rows = triage(CORE_ABSTRACTS)
''')

markdown("export-notes", """
### 4c. Save and inspect the CSV

Review the `status` column and use `arxiv_id` to find the source. The `source`
column records the requested model or identifies prepared sample rows.
""")

code("export", '''
import csv

CSV_PATH = "triage_table.csv"
columns = ("field", "title", "arxiv_id", *OUTPUT_FIELDS, "source", "status")
with open(CSV_PATH, "w", newline="", encoding="utf-8") as output:
    writer = csv.DictWriter(output, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} rows to {CSV_PATH}.")
for row in rows:
    print(f"{row['arxiv_id']} | {row['status']} | {row['result']}")
''')

markdown("download-notes", """
### Download your CSV

Run this cell, or download `triage_table.csv` from Colab's **Files** sidebar.
Download it before closing or resetting the temporary runtime.
""")

code("download", '''
from google.colab import files

files.download(CSV_PATH)
''')

markdown("experiment-notes", """
## 5. Compare two prompts and verify a claim

Keep the abstract and model fixed. Change the prompt to request a supporting
quote. Compare both replies with the abstract. For the Milan paper, check the
location and the reported percentage error. Did the response use the correct
quantity and say what it measured? In sample mode, compare the prepared pair.
""")

code("compare", '''
record = CORE_ABSTRACTS[1]
print(record["title"], "\\n", record["abstract"], "\\n")

prompts = (
    "State the main result in one sentence.",
    "State the main result in one sentence and quote a short phrase from the abstract that supports it.",
)
sample_answers = (
    "The models forecast next-day pollutant levels in Milan with about 30% error.",
    'The models forecast next-day pollutant levels in Milan. The abstract reports "a percentage error of around 30%".',
)

for index, prompt in enumerate(prompts):
    if USE_SAMPLE_RESPONSES:
        answer = sample_answers[index]
    else:
        reply = ask(
            model=MODEL, messages=[{"role": "user", "content": f"{prompt}\\n\\n{record['abstract']}"}],
            temperature=0, reasoning_effort="none", max_completion_tokens=192,
        )
        answer = reply.choices[0].message.content if reply.choices else None
    print(prompt, "\\n", answer or "No answer text returned.", "\\n")
''')

markdown("rag-intro", """
## 6. Retrieve passages and answer from them

Literature triage repeats one request across all the selected papers. In
retrieval-augmented generation (RAG), you start with one question, retrieve a
few relevant passages, and include those passages in the model's prompt. This
lets you check which documents support the answer.

### Install ChromaDB

Run this cell for vector retrieval. ChromaDB's first use downloads a local
embedding model. If the install or download is blocked, skip it and set
`USE_KEYWORD_RETRIEVAL = True` below. In sample mode, skip this cell and use
the default question.
""")

code("install-chroma", '%pip -q install "chromadb==1.5.9" "tokenizers==0.22.2"')

markdown("rag-retrieve-notes", """
### 6a. Retrieve relevant abstracts

Both retrieval paths search all 12 embedded abstracts. ChromaDB compares
embeddings, which are numeric representations of the text. Keyword retrieval
counts shared words and gives rarer words more weight. Run the cell and note
which papers it finds.
""")

code("rag-retrieve", r'''
DEMO_QUESTION = "Which of these papers uses satellite data, and what is it trying to predict?"
QUESTION = DEMO_QUESTION
USE_KEYWORD_RETRIEVAL = False

if USE_SAMPLE_RESPONSES or USE_KEYWORD_RETRIEVAL:
    import re
    from collections import Counter

    def words(text):
        return set(re.findall(r"[a-z]+", text.lower()))

    query_words = words(QUESTION)
    document_words = [words(f"{record['title']} {record['abstract']}") for record in ABSTRACTS]
    frequency = Counter(word for document in document_words for word in document)
    scores = [
        sum(1 / frequency[word] for word in sorted(query_words & document))
        for document in document_words
    ]
    ranked = sorted(range(len(ABSTRACTS)), key=scores.__getitem__, reverse=True)
    retrieved = [ABSTRACTS[index] for index in ranked[:3]]
    print("Keyword retrieval")
else:
    import chromadb
    from chromadb.config import Settings

    vector_db = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))
    collection = vector_db.get_or_create_collection("great-basin-abstracts")
    records_by_id = {record["id"]: record for record in ABSTRACTS}
    collection.upsert(
        ids=list(records_by_id),
        documents=[f"{record['title']}\n{record['abstract']}" for record in ABSTRACTS],
    )
    search_result = collection.query(query_texts=[QUESTION], n_results=3)
    retrieved = [records_by_id[arxiv_id] for arxiv_id in search_result["ids"][0]]
    print("ChromaDB vector retrieval")

for record in retrieved:
    print(f"[{record['id']}] {record['title']}")
''')

markdown("rag-answer-notes", """
### 6b. Generate an answer using the retrieved evidence

The prompt contains the question, retrieved abstract text, and each abstract's
arXiv ID. Ask the model to use that evidence and cite the IDs.
""")

code("rag-answer", r'''
passages = "\n\n".join(
    f"[{record['id']}] {record['title']}\n{record['abstract']}"
    for record in retrieved
)
prompt = (
    "Answer the question using the passages below. Cite each claim with a bracketed arXiv ID "
    "from the passages. If the passages do not contain the answer, say so.\n\n"
    f"Question: {QUESTION}\n\nPassages:\n{passages}"
)

if not USE_SAMPLE_RESPONSES:
    reply = ask(
        model=MODEL, messages=[{"role": "user", "content": prompt}],
        temperature=0, reasoning_effort="none", max_completion_tokens=320,
    )
    rag_answer = (reply.choices[0].message.content if reply.choices else None) or "No answer text."
elif QUESTION == DEMO_QUESTION:
    rag_answer = (
        "The Milan urban air pollution study uses Sentinel-5P satellite observations and "
        "forecasts next-day levels of five major pollutants [2405.19901v1]."
    )
else:
    rag_answer = "Restore the default question and rerun retrieval to use the prepared answer."

print(rag_answer)
''')

markdown("rag-check-notes", """
### 6c. Check the cited abstracts

Open the passages named in the answer. Find the words that support which
satellite data the paper used and what the study forecast. If a citation is
missing or does not support the claim, flag it for review.
""")

code("rag-check", r'''
cited = [record for record in retrieved if f"[{record['id']}]" in rag_answer]
if not cited:
    print("No retrieved arXiv ID was cited in the expected format. Review the answer against the retrieved passages.")
for record in cited:
    print(f"[{record['id']}] {record['title']}\n{record['abstract']}\n")
''')

markdown("extension", """
### Scale the batch if time allows

- With the instructor's go-ahead, change `triage(CORE_ABSTRACTS)` in section 4b
  to `triage(ABSTRACTS)` for the full 12-abstract run in live mode. Rerun 4b and
  4c, then download the new CSV.
- Revisit [retrieval-augmented generation](https://jgarciamesa.github.io/great-basin-llm-api-lesson/simple-rag.html)
  or explore [streaming and tool calls](https://docs.rc.asu.edu/ai/api/chat/).
  Live API calls require a valid credential.

## Wrap up

Check one CSV row and one RAG citation against their source abstracts.
Explain which response field helps you recognize a truncated answer. Keep
your Drive copy or download your notebook and CSV. Delete the session key from
Colab **Secrets** after the workshop. Sample mode remains available for review.

Adapted for Colab from Juan José García Mesa's
[Using an API to Communicate with a Model](https://github.com/jgarciamesa/llm-api-lesson).
Dataset provenance is in the [original data README](https://github.com/jgarciamesa/llm-api-lesson/blob/main/workshop/data/README.md).
Lesson license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
""")


notebook = nbf.v4.new_notebook(
    cells=cells,
    metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
)
nbf.validate(notebook)
nbf.write(notebook, HERE / "talking_to_a_model.ipynb")
