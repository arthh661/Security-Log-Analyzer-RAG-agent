# Security-Log-Analyzer-RAG-Agent
# Intelligent SIEM — AI-Augmented Security Log Analyzer

A security log analyzer that pairs classical statistical/ML anomaly detection with a retrieval-augmented AI agent — so it can both automatically flag suspicious activity and answer plain-English questions about the logs, grounded in real data rather than guesses.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Status](#project-status)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Evaluation Methodology](#evaluation-methodology)
- [License](#license)

## Overview

Traditional log analyzers rely on static rules (`if failed_logins > 5: alert()`). This project reimagines that idea with:

- A **PostgreSQL + pgvector** log warehouse instead of flat files
- **Statistical and ML-based anomaly detection** (EWMA control charts, Isolation Forest) instead of hardcoded thresholds
- A **tool-calling AI agent** that answers natural-language questions about the logs by querying the database directly, not by hallucinating an answer

Goal: catch brute-force attempts, credential stuffing, impossible-travel logins, and similar patterns — and explain *why* each one was flagged.

## Features

- [ ] Structured log ingestion & parsing (auth logs, access logs)
- [ ] SQL log warehouse with time-based partitioning and indexed queries
- [ ] Hand-built EWMA statistical baseline detector
- [ ] Isolation Forest / PyOD-based ML anomaly detection
- [ ] Embedding-based semantic log search (pgvector + sentence-transformers)
- [ ] RAG agent with SQL and vector-search tools (Claude API function calling)
- [ ] FastAPI backend + Streamlit dashboard
- [ ] Synthetic-attack evaluation harness (precision/recall reporting)

## Architecture

```mermaid
graph TD
    A[Log sources] --> B[Ingestion and SQL warehouse]
    B --> C[Anomaly detection engine]
    B --> D[Embedding index]
    C --> E[RAG agent]
    D --> E
    E --> F[API and dashboard]
```

- **Log sources** — auth logs, access logs (real dataset or synthetic generator with planted attacks)
- **Ingestion & SQL warehouse** — parses raw logs into structured Postgres tables
- **Anomaly detection engine** — EWMA control charts + Isolation Forest
- **Embedding index** — pgvector-backed semantic search over log text
- **RAG agent** — Claude-powered agent with SQL and vector-search tools
- **API + dashboard** — FastAPI service and a Streamlit UI

## Tech Stack

| Layer | Tools |
|---|---|
| Language | Python |
| Database | PostgreSQL, pgvector |
| Data processing | pandas |
| Anomaly detection | scikit-learn, PyOD |
| Embeddings | sentence-transformers |
| Agent / LLM | Claude API (function calling) |
| Backend | FastAPI |
| Dashboard | Streamlit |

## Project Status

Actively in development. Current phase: **Phase 0 — Scoping**.

| Phase | Description | Status |
|---|---|---|
| 0 | Define target, choose/generate log data | In progress |
| 1 | Build SQL log warehouse | Not started |
| 2 | Statistical baseline (EWMA) | Not started |
| 3 | ML anomaly detection (Isolation Forest) | Not started |
| 4 | Embeddings & vector search | Not started |
| 5 | RAG agent (tool-calling) | Not started |
| 6 | Productionization & evaluation | Not started |

## Getting Started

> Setup instructions will be filled in as each phase is built. The skeleton below reflects the intended final structure.

### Prerequisites
- Python 3.11+
- PostgreSQL 16+ with the `pgvector` extension
- An Anthropic API key (for the agent layer)

### Installation
```bash
git clone https://github.com/<your-username>/intelligent-siem.git
cd intelligent-siem
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Environment variables
```
DATABASE_URL=postgresql://user:password@localhost:5432/siem
ANTHROPIC_API_KEY=your_key_here
```

### Running the pipeline
```bash
python scripts/ingest_logs.py       # parse raw logs into Postgres
python scripts/run_detection.py     # run EWMA + Isolation Forest
python scripts/build_embeddings.py  # populate the pgvector index
uvicorn app.main:app --reload       # start the API
streamlit run dashboard/app.py      # start the dashboard
```

## Project Structure

```
intelligent-siem/
├── data/                 # raw and sample log data
├── scripts/               # ingestion, detection, embedding pipelines
├── app/                    # FastAPI backend
│   ├── agent/              # tool-calling agent + tool definitions
│   └── main.py
├── dashboard/              # Streamlit dashboard
├── sql/                     # schema, migrations
├── notebooks/               # exploratory analysis
├── tests/
└── README.md
```

## Evaluation Methodology

Real security logs rarely come with labeled ground truth, so this project evaluates detection quality by injecting synthetic, known attack patterns (brute force, credential stuffing, impossible travel) into otherwise normal log data, then measuring precision and recall against those planted events. Full methodology and results will be documented in `docs/evaluation.md` as Phase 6 is completed.

## License

MIT

## Author

Aarth — CS Engineering, University of Allahabad
Part of a broader SDE + AI/ML portfolio.
    
