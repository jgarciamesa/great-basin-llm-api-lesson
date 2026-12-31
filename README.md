# Scaling Research with a Large Language Model API

A Carpentries Workbench lesson for the **Great Basin Workshop on AI-Enabled
Research and Education** at the University of Nevada, Reno. The tentative
program lists Hands-on I for Monday, February 8, 2027, from 1:00 to 2:30 p.m.
Pacific. [Workshop program](https://sites.google.com/view/great-basin-ai-workshop/program)

## Teach or follow the lesson

Share the [workshop home page](https://jgarciamesa.github.io/great-basin-llm-api-lesson/home.html) with participants.

For the teaching materials, open the [published lesson](https://jgarciamesa.github.io/great-basin-llm-api-lesson/),
[participant handout](workshop/02_participant_handout.md), or
[notebook in Google Colab](https://colab.research.google.com/github/jgarciamesa/great-basin-llm-api-lesson/blob/main/episodes/data/talking_to_a_model.ipynb).

In a standard Colab CPU runtime, learners make an API request to ASU Research
Computing, produce a literature-triage CSV, compare prompts and verify a claim,
then build a retrieval-augmented generation workflow. The instructor provides
keys for the session. The notebook reads the key from Colab Secrets and includes
prepared responses for practice without live API access.

| Path | What it contains |
| --- | --- |
| `episodes/` | The five main lessons, from introducing the API through retrieval-augmented generation. |
| `episodes/data/` | The canonical Colab notebook, its generator, and 12 public abstracts. |
| `learners/` | Setup and a reference guide. |
| `instructors/` | Run of show, rehearsal checklist, and troubleshooting under the site’s **Instructor View**. |
| `profiles/` | Audience and prerequisites. |
| `workshop/` | The workshop delivery kit, including the handout and a notebook copy. |
| `config.yaml` | Workbench title, navigation, and repository metadata. |

## Build and maintain the site

- Push lesson source updates to `main`. The **01 Maintain: Build and Deploy
  Site** workflow builds the site with Carpentries Workbench. GitHub Pages
  serves the generated root of `gh-pages`.
- Keep the **Add Home to the lesson sidebar** build step when updating the
  Workbench workflow. It inserts the top-level Home link in the Varnish theme.
- Preview locally with `Rscript -e 'sandpaper::build_lesson(".")'` if the
  Workbench package is installed.
- Run `python3 workshop/_gen_notebook.py` after changing the notebook source.
  This regenerates both notebook files. Run `python3 workshop/_smoke_test.py`
  to check the core notebook offline. Both commands use `nbformat`.

## Credit

Adapted from Juan José García Mesa's
[Using an API to Communicate with a Model](https://github.com/jgarciamesa/llm-api-lesson).
See [CITATION.cff](CITATION.cff) for citation details and [LICENSE.md](LICENSE.md)
for the lesson and software licenses.
