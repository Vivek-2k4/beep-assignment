# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Implementation

The backend has been implemented using Python and Flask. It processes job listings from `data/jobs.json`, applies fresher eligibility filtering, normalizes city names, removes duplicate listings, and returns results sorted by posting date (newest first).

## Tech Stack
- Python
- Flask
- Gunicorn

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
python app.py
```

The API runs at `http://127.0.0.1:5000`.

## API Documentation

### GET /jobs

Returns fresher-friendly job listings.

**Supported query parameters:**

| Parameter | Description |
|---|---|
| `city` | Filter jobs by city |
| `q` | Search job titles |

**Examples:**

```text
/jobs
/jobs?city=Pune
/jobs?q=analyst
/jobs?city=Pune&q=analyst
```

## Running Tests

Run the provided test suite:

```bash
python -m pytest -q
```

**Current test status:** All 3 provided tests pass.

## Deployment

The backend is deployed on Render and publicly accessible.

**Live API:** https://beep-assignment-z7at.onrender.com/jobs

Example endpoints:
- `/jobs`
- `/jobs?city=Pune`
- `/jobs?q=analyst`
- `/jobs?city=Pune&q=analyst`