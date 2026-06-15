# AEGIS LAUNCH INTELLIGENCE
# AI-Powered Low-Cap Cryptocurrency Discovery & Intelligence Platform

## Overview

Aegis Launch Intelligence is a locally hosted AI-powered intelligence platform designed to discover promising newly launched and low-market-cap cryptocurrency projects before they become widely known.

## Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python 3.11 + FastAPI |
| Database | PostgreSQL |
| Cache | Redis |
| AI Engine | Qwen 3 4B via Ollama |
| Embeddings | all-MiniLM-L6-v2 |
| Vector Store | FAISS |
| Dashboard | Vite + Vanilla JS |

## Quick Start

### 1. Setup Python Environment

```bash
cd aegis/backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
copy .env.example .env
# Edit .env with your settings
```

### 3. Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Access

- **API Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/api/v1/system/health
- **System Status:** http://localhost:8000/api/v1/system/status

## Project Structure

```
aegis/
├── backend/           # Python FastAPI backend
│   ├── app/           # Application code
│   │   ├── api/       # REST API endpoints
│   │   ├── agents/    # Intelligence agents
│   │   ├── collectors/# Data source collectors
│   │   ├── models/    # Database models
│   │   ├── schemas/   # Pydantic schemas
│   │   ├── services/  # Business logic
│   │   ├── scoring/   # Opportunity ranking
│   │   ├── intelligence/ # AI & embeddings
│   │   ├── learning/  # Meta-learning
│   │   └── utils/     # Utilities
│   └── requirements.txt
├── dashboard/         # Vite + JS frontend
└── data/              # FAISS indexes, logs, models
```

## Development Stages

- [x] Stage 0: Architecture & Planning
- [x] Stage 1: Core Backend Foundation
- [ ] Stage 2: Database Layer
- [ ] Stage 3: Dashboard v1
- [ ] Stage 4-30: See roadmap
