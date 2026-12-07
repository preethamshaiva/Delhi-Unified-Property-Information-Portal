# Delhi Unified Property Information Portal (UPIP)

UPIP is a local hackathon prototype for a single-property search across simulated Delhi ownership and encumbrance registries. **All records, names, addresses and institutions in this project are fictional demonstration data.** It neither contacts nor scrapes a government system.

live here :https://upip-delhi-preethkmj.embarko.app

## Quick start

Use two terminals from the repository root.

```bash
# Terminal 1 — backend
cd backend
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python ../data/seed.py
uvicorn main:app --reload
```

```bash
# Terminal 2 — frontend
cd frontend
npm install
npm run dev
```

Open the Vite address printed in the terminal (normally `http://localhost:5173`). The FastAPI interactive documentation is at `http://127.0.0.1:8000/docs`.

Run tests:

```bash
cd backend
pytest -q
```

## Demo logins

All demo accounts use password `Demo@123`.

| Username | Role | Access |
|---|---|---|
| `citizen_demo` | Citizen | Basic report; encumbrance amounts are restricted |
| `bank_demo` | Bank officer | Full report including loan/charge amounts |
| `official_demo` | Government official | Full report, audit log, dashboard and review queue |

## Five demo searches

| Scenario | Search input | Expected result |
|---|---|---|
| Clear urban property | `A-14, Saket` | `CLEAR` |
| Bank loan | `DORIS/2019/000992` | `ENCUMBERED` through CERSAI |
| Company charge | `Shop 12, Lajpat Nagar II` | `ENCUMBERED` through MCA21 |
| Rural record | `112/3` | Rural DLRC property (`UPIP-DL-R-0001`) |
| Manual review | `UPIP-DL-R-0003` | `NEEDS REVIEW`; abbreviated debtor name is flagged |

## Architecture

```text
React + Tailwind portal
          |
     FastAPI API
          |
  resolver → canonical Unified Property ID
          |
integration adapters → common report schema
    |          |          |          |
  DORIS      DLRC      CERSAI      MCA21
  mock       mock       mock        mock
          |
  SQLite fictional demo data
```

`backend/mock_sources/` contains four independent source routers. They intentionally return different field names and structures, like real legacy systems. `backend/integration/adapters.py` is the source-specific boundary that normalizes those responses; an official API could replace a mock behind its adapter without changing report consumers.

`backend/services/resolver.py` accepts a UPID, deed number, Khasra/Khewat number, or plot/flat + locality and maps it to one property. `entity_resolution.py` compares owner/debtor names and addresses conservatively, attaching a confidence score and manual-review flag to uncertain matches. Searches are logged in SQLite; the official dashboard derives counts from the consolidated reports.

## Resilience demo

As `official_demo`, the API permits toggling a mock source at `PUT /api/official/sources/{SOURCE}` with `{"available": false}`. A report will keep all available-source results and show a partial-results warning. This endpoint is intentionally exposed for hackathon demos through FastAPI docs; production deployment would use operational health checks and protected administration.

## Project layout

```text
backend/             API, source mocks, adapters, services, auth and tests
frontend/            Vite + React + Tailwind interface
data/seed.py         Repeatable fictional-data seed script (30 properties)
```
