"""Run the Colab notebook's core cells locally with prepared and mock API responses."""

import csv
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import nbformat


WORKSHOP = Path(__file__).resolve().parent
NOTEBOOK = WORKSHOP.parent / "episodes/data/talking_to_a_model.ipynb"
CORE_CELLS = (
    "first-call", "read-response", "load-data", "batch", "export", "compare",
    "rag-retrieve", "rag-answer", "rag-check",
)


def run_cell(cells, name, state):
    exec(compile(cells[name], name, "exec"), state)


def csv_rows():
    with Path("triage_table.csv").open(encoding="utf-8", newline="") as csv_file:
        return list(csv.DictReader(csv_file))


def smoke_test(cells):
    sample = {}
    run_cell(cells, "settings", sample)
    sample["USE_SAMPLE_RESPONSES"] = True
    run_cell(cells, "connect", sample)
    for name in CORE_CELLS:
        run_cell(cells, name, sample)
    assert sample["client"] is None
    assert len(sample["ABSTRACTS"]) == 12
    assert len(csv_rows()) == 3
    assert all(row["status"] == "ok" and row["source"] == "prepared sample" for row in csv_rows())
    assert len(sample["retrieved"]) == 3
    assert [record["id"] for record in sample["cited"]] == ["2405.19901v1"]

    requests = []
    batch_replies = []

    def ask(**request):
        requests.append(request)
        if "response_format" not in request:
            content = request["messages"][0]["content"]
            if "Passages:" in content:
                assert "[2405.19901v1]" in content
                answer = "It forecasts next-day pollutant levels [2405.19901v1]."
            else:
                answer = "Example reply."
            return SimpleNamespace(
                model_dump=lambda: sample["response_data"],
                choices=[SimpleNamespace(message=SimpleNamespace(content=answer))],
            )
        assert request["response_format"]["json_schema"]["strict"]
        text, finish = batch_replies.pop(0) if batch_replies else (
            json.dumps({"summary": "Summary", "method": "Method", "result": "Result"}),
            "stop",
        )
        return SimpleNamespace(choices=[
            SimpleNamespace(message=SimpleNamespace(content=text), finish_reason=finish),
        ])

    live = {}
    run_cell(cells, "settings", live)
    live["ask"] = ask
    live_cells = dict(cells)
    live_cells["rag-retrieve"] = cells["rag-retrieve"].replace(
        "USE_KEYWORD_RETRIEVAL = False", "USE_KEYWORD_RETRIEVAL = True",
    )
    for name in CORE_CELLS:
        run_cell(live_cells, name, live)
    assert len(requests) == 7
    assert len(csv_rows()) == 3
    assert all(row["status"] == "ok" for row in csv_rows())
    assert [record["id"] for record in live["cited"]] == ["2405.19901v1"]

    batch_replies.extend([("[]", "stop"), ('{"summary":"only one field"}', "stop"), (None, "length")])
    run_cell(cells, "batch", live)
    run_cell(cells, "export", live)
    assert len(csv_rows()) == 3
    assert {row["status"] for row in csv_rows()} == {"review: incomplete or invalid response"}

    live["rows"] = live["triage"](live["ABSTRACTS"])
    run_cell(cells, "export", live)
    assert len(csv_rows()) == 12


if __name__ == "__main__":
    assert NOTEBOOK.read_bytes() == (WORKSHOP / "03_notebook_talking_to_a_model.ipynb").read_bytes()
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(notebook)
    cells = {cell.id: cell.source for cell in notebook.cells if cell.cell_type == "code"}
    assert all(not cell.get("outputs") for cell in notebook.cells)

    previous_dir = Path.cwd()
    with TemporaryDirectory() as temp:
        os.chdir(temp)
        try:
            smoke_test(cells)
        finally:
            os.chdir(previous_dir)
    print("Sample mode, structured output, invalid replies, CSV export, and RAG citation checks passed.")
