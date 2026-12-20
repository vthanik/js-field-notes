# Setting up Python projects for agentic coding and refactoring

Real Python Podcast, episode 322. Christopher Bailey with Christopher Trudeau, in their regular PyCoder's Weekly roundup. Published 11 December 2026, runtime 53:01.

Timestamps point into `transcript.txt` in this folder (kept local, not in git). The transcript is machine generated, so names may be off; see "Things I could not confirm".

## Why this episode matters next to 323

Episode 323 gave the reasoning: Simon Willison says agents copy whatever conventions a project already has, so he starts every project from a template with tests and CI. Episode 322 gives the recipe. Bailey walks through two Real Python tutorials that turn "how the agent should behave" into tools the agent cannot skip: a linter, a type checker, tests with coverage, and pre-commit hooks.

Bailey's summary of the first tutorial [09:00]: written instructions alone "can miss things, misinterpret things", so put the rules into "concrete project structure" and "guardrails that can't be skipped, ignored, or misinterpreted".

## Part 1: setting up a project for agentic coding [08:38 to 15:04]

Tutorial: "How to Set Up a Python Project for Agentic Coding", by Isabel Zimmerman (Bailey's guest on episode 321). He calls it intermediate: you need the terminal, basic packaging and Git.

The order the tutorial builds things in:

1. **Scaffold with uv.** `src/` layout with the package folder and `__init__.py`, plus `pyproject.toml`, `README.md`, `.gitignore` and `.python-version`. First commit: "initial project scaffold" [10:40].
2. **Ruff for linting and formatting.** `uv add --dev ruff`, then a `[tool.ruff]` table in `pyproject.toml`. The one setting Bailey reads out is `line-length = 80`, plus import sorting rules [11:26].
3. **mypy for types**, added the same way with its own config table [12:25].
4. **pytest and pytest-cov**, configured in `pyproject.toml`. The example app is deliberately throwaway so the focus stays on the scaffolding [12:36].
5. **pre-commit**, so every check runs on every commit. This one needs a `.pre-commit-config.yaml` and installing the hooks [13:09].
6. **AGENTS.md** that tells the agent to use those tools, split into development workflow and documentation, with what to run, when and why [14:07].
7. **Secrets** in a `.env` file listed in `.gitignore` [14:30].

The crux, in Bailey's words: "using these tools and then configuring them versus trying to do that all through text files that might not get enforced" [14:49].

A minimal sketch of the commands, assembled from what the episode says. The tutorial's exact config values were not read out, and realpython.com blocked my fetch, so treat the details as a starting point, not the tutorial's text:

```bash
uv init --lib myproject && cd myproject      # src/ layout
uv add --dev ruff mypy pytest pytest-cov pre-commit
uv run ruff check --fix . && uv run ruff format .
uv run mypy src
uv run pytest --cov
uv run pre-commit install                    # after writing .pre-commit-config.yaml
```

## Part 2: refactoring with an AI agent [15:06 to 19:11]

Tutorial: "How to Refactor Python Code With an AI Agent". Needs Python 3.10 or later, Git, uv and a coding agent; the tutorial uses Claude Code on a small command line tool you download.

The workflow, in order:

1. **Same quality tools as Part 1,** plus Ruff rules aimed at refactoring. Example: `C901` flags functions whose cyclomatic complexity is too high [16:06].
2. **Refactoring rules go in AGENTS.md** [16:38].
3. **Diagnose first.** Profile the working code, then look for code smells [16:48].
4. **Write a refactoring plan.**
5. **Check that tests pin the current behavior** before anything changes.
6. **Let the agent apply one refactoring at a time** [18:36].

The tutorial has two tables of smells, each with a suggested fix. This part is directly reusable as a review checklist:

| Who writes it | Smell | Fix |
|---|---|---|
| People | Several levels of nested `if` | Guard clauses with early returns |
| People | Dead code nothing calls, magic numbers, duplicated code | Delete, name the constant, extract |
| Agents | "Bloated procedures": one function that handles everything | Split into smaller functions |
| Agents | Copy-pasted blocks, sometimes the same function under a different name | Merge into one |

Bailey's verdict on both tutorials: they make you "feel more in control" and give "more consistent results" that you can keep maintaining [19:00].

## The rest of the roundup, briefly

**Polars 2.2** [02:18]. Some SQL joins now work in streaming mode, for data too big for memory.

**A bug report done right** [03:20]. Trudeau found that Tachyon, the new statistical profiler in Python 3.15, showed no data on macOS with its asyncio aware flag on. Before blaming the tool he tried running as superuser, used Real Python's sample code, cut his code down to a toy, had a colleague run it on Linux (worked) and tried an older Mac (same failure). Only then did he post on the Python discussion forum. Within a couple of days a Tachyon author confirmed a known macOS bug with a fix in the next release. His note: in about 20 years of Python it was the first problem he had hit in the standard library or interpreter.

**Goose typing** (Trey Hunner) [19:14]. Python lets `isinstance` answer duck typing questions. The term is Alex Martelli's. The audio version is hard to follow, so here is the core of it in code:

```python
from collections.abc import Iterable

class Countdown:
    def __iter__(self):
        return iter([3, 2, 1])

isinstance(Countdown(), Iterable)   # True, with no inheritance
```

`Iterable` is an abstract base class whose metaclass hooks `isinstance` (through `__instancecheck__`) and reports True for any class that defines `__iter__`. Trudeau's view: once a language is dynamic, duck typing is the right default; strict type hints can balloon to "three lines of code to express the type" [30:00].

**Django ORM support across databases** (Paolo Melchiorre) [31:46]. A proposed feature matrix for PostgreSQL, SQLite, MariaDB, MySQL and Oracle. The example data is labeled fictional and only there to start a discussion. The goal is a table generated from Django's own code. Full text search is PostgreSQL only in the ORM today.

Trudeau's database advice from that segment [38:20 to 43:10]:

* Start with SQLite and move only when you hit trouble, which "will take a long time".
* Testing on SQLite locally and running another database in production is where things break. Example: `JSONField` works on all five backends as of Django 6.1, but SQLite needs the right build or extension, PostgreSQL has two kinds of JSON fields, and Oracle does not support scalars.
* Litestream copies every SQLite transaction to somewhere like an S3 bucket, which answers the "it's only one file" backup worry. He cites Michael Kennedy moving systems from Postgres to SQLite and seeing up to 300 to 400 times speedups in some cases.

**gilguard** (Michael Kennedy) [43:13]. On free-threaded Python (3.14 and later), importing one extension that doesn't declare itself free-thread safe turns the GIL back on for the whole process, and the only sign is a warning that is easy to lose in startup logs. Import `gilguard` first and that moment raises an exception naming the culprit. Running it as a module scans installed packages for offenders. Related tracker: py-free-threading.github.io.

**Pytml** [47:37]. A 15 KB alternative to PyScript built on Pyodide. One script tag, Python inside `<py>` tags, HTML ids visible from Python, packages via micropip. Bailey hit errors in its docs demos.

**polars-stats** [50:30]. SciPy's stats distributions as Polars expressions, so the query optimizer can still see them in lazy and streaming queries. The Rust core was written with AI help and tested against `scipy.stats`.

## What we should take from this

The verdict: copy Part 1 once and turn it into our starter template, which is exactly what Simon does in 323. The setup is a one-time cost; after that, each new project starts with the guardrails already in place.

1. **Move rules out of prose and into tools.** If a rule can be checked by Ruff, mypy or a test, enforce it with that tool and delete the sentence from AGENTS.md. Cost: about an hour to set up, then a few seconds of pre-commit on every commit, and the occasional fight with a rule you disagree with.
2. **Keep AGENTS.md to commands and order.** "Run `uv run pytest` before committing" earns its place. "Write clean code" doesn't, because the model already knows that, which is Simon's point in 323.
3. **Refactor in single steps behind pinned tests.** The real cost is writing tests that capture current behavior before touching anything. Skip that and you can't tell a refactor from a regression.
4. **Review agent output against the "agent smells".** Look specifically for one function doing everything and for near-duplicate blocks under different names. These are quick to spot and cheap to fix while the diff is small.
5. **Outside Python, use the same pattern.** For the JavaScript in this course repo the equivalent would be ESLint and Prettier wired into a pre-commit hook. I haven't checked how much that would flag in the current lesson code.

## Things I could not confirm

* The exact config each tutorial recommends. realpython.com sits behind a Cloudflare check that blocked this container, so everything here comes from what Bailey read out on air.
* The refactoring tutorial's author. The audio sounds like "Lea Adonis", and the show notes don't name anyone. Episode 315 names a Real Python author Leodanis Pozo Ramos, which is probably who this is.
* Some names are spelled from audio: Francesco Bruzzesi (polars-stats), and the Pytml author, heard as "Azwath R" with the handle "nodeX-ar".
* The Real Python episode number for Isabel Zimmerman. Bailey says "last week", which matches 321 (Positron) in the feed.
