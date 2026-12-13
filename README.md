# SkillForge for Data Engineering

## Online classroom

The GitHub Pages edition provides the full curriculum, reference code, hints, solutions,
and knowledge checks. Completion is saved in this browser only; it is not synchronized
between devices. SQL and Python execution requires the local app described below.

### Publish to GitHub Pages

Push this project to the `main` branch of `skillforge-for-data-engineering`, then set
the repository's **Settings > Pages > Source** to **GitHub Actions**. The included
[Pages workflow](.github/workflows/pages.yml) tests, builds, and deploys the site.
Future pushes to `main` publish updates automatically.

To build locally, run `python build_pages.py`. The generated `_site` directory is
ignored by Git. The build uses fresh sample data and never copies local learner databases.

To preview, run `python -m http.server 8080 --directory _site` and open
`http://localhost:8080`. Run `node --test tests/pages-api.test.cjs` to test browser progress.

## Local classroom

A zero-dependency local Python web application for teaching the foundations of data engineering through an instructor-led class sequence. The curriculum starts with data and database concepts, then builds through Python, SQL, file-based data work, ETL, warehouse modeling, Azure SQL, Microsoft Fabric, Power BI, governance, operations, and technical leadership.

The class sequence is ordered by prerequisites and can be taught on a flexible schedule. Each class includes:

- Instructor prompts, concept explanations, a live-demo reference, discussion prompts, and a recap
- Prerequisite classes and suggested pre-reading links, prioritizing official documentation and selected beginner-friendly tutorials
- A hands-on exercise and knowledge check, with saved local progress
- A runnable SQL or Python lab where the topic supports it

Selected Azure, Fabric, Power BI, governance, and operations classes also include official Microsoft Learn screenshots with accessible descriptions and links to their source documentation. These images load from Microsoft Learn when viewed, so an internet connection is needed to display them.

The interface defaults to the low-glare Warm Slate theme and offers a Warm Paper light theme saved in the browser. Reference code blocks include a one-click copy control.

The initial foundations include Python values, control flow, functions, and collections; SQL `SELECT`, filtering, aggregation, joins, and window functions; and Python CSV/JSON and NumPy/pandas concepts. Later labs introduce ETL quality, incremental loading, orchestration, and integration.

## Local Lab Scope

SQL exercises run against a local SQLite practice database, and Python exercises run in the local app process. The portal does not connect to Azure or Microsoft Fabric. PySpark and Fabric notebook examples are reference code; their local labs use small standard-Python exercises and do not execute Spark. Run the PySpark examples in a Fabric notebook to practice distributed execution. DAX, T-SQL-specific features, cloud pipelines, and NumPy/pandas examples are instructional references unless a class explicitly provides a local runnable lab.

## Quick Start

Requires Python 3.10+ and uses only the Python standard library (no `pip install` needed).

```powershell
python app.py
```

By default, the portal opens at `http://127.0.0.1:8765`.

### Optional flags

- `--port 9000` — use a custom port
- `--no-browser` — start without opening a browser tab

## Project Structure

- `app.py` — small command-line entry point
- `curriculum.py` — compatibility import for existing scripts
- `academy/config.py` — shared application paths and defaults
- `academy/database.py` — SQLite setup and persistence
- `academy/lab_runner.py` — SQL/Python lab execution and answer checking
- `academy/service.py` — application use cases, independent of HTTP
- `academy/http_server.py` — HTTP routes and static asset delivery
- `academy/curriculum/track_catalog.py` — reusable source-track lesson content
- `academy/curriculum/class_sequence.py` — beginner foundations and ordered class assembly
- `academy/curriculum/screenshots.py` — sourced Microsoft Learn visuals mapped to cloud classes
- `static/index.html` — semantic page structure
- `static/css/styles.css` — presentation and responsive layout
- `static/js/api.js` — browser API requests
- `static/js/app.js` — browser navigation, lab, quiz, and progress behavior
- `tests/` — standard-library unit and curriculum checks
- `data/` — created on first run for local practice and progress databases

## Run Tests

```powershell
python -m unittest discover -s tests -v
```
