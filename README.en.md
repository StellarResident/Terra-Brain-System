# Terra Brain System (Prototype v0)

[한국어 → README.md](README.md) · [日本語 → README.ja.md](README.ja.md)

A RAG (retrieval-augmented generation) system that routes each question to the right **department** and answers **only from that department's documents, with citations**.
It is a learning and portfolio project: built **from scratch without a framework** to understand how RAG works, and **measured** at every step.

![Architecture](terra_brain_map_2026-12-04.en.png)

> **Status: prototype (v0).** This version shows how a hand-built RAG works, together with measured results.
> The next stage (the "formal" version) will replace the internals with a framework such as LangChain, LlamaIndex or Haystack and compare it against this implementation using the same documents and questions.

## What it does

```
Question → Router (which department?) → Retrieval (that department's chunks) → Local LLM (answers from the chunks only) → Answer + citations
```

| Component | Description |
|---|---|
| **Router** | Picks a department by cosine similarity between the question and each department's centroid (the mean of its chunk embeddings). Adopted after comparing against a keyword router on the same questions |
| **Retrieval** | Searches inside the chosen department first. If the department's best chunk scores more than 0.05 below the best chunk overall, it falls back to searching everything. Top 3 chunks are used |
| **Answer generation** | Local LLM (Gemma-4-12B-it, 4-bit). Department-specific tone plus common rules. If the documents do not contain the answer, it says so ("not answerable from the documents") |
| **Knowledge base** | 10 departments (network, security, system, ai, quantum, database, programming, algorithm, cloud, devops), 62 documents, 425 chunks |
| **Operations log** | One JSONL line and one MySQL `call_logs` row per question. The question text is never stored, only its length |
| **Aggregation and anomaly detection** | Log summaries (Python and SQL) and Isolation Forest anomaly detection (**demo-level prototype**) |

## Tech stack

Python 3.14 · sentence-transformers (**bge-m3** embeddings) · NumPy · scikit-learn · PyTorch / Transformers (Gemma-4-12B-it, bitsandbytes 4-bit) · FastAPI + Uvicorn (LLM server) · MySQL 8 · Docker / Docker Compose · WSL2

Environment: Windows 11, RTX 5080 (16 GB). The 4-bit LLM uses about 7 GB of VRAM. Retrieval and routing run fine on CPU (about 0.1–0.3 s per search).

## How to run

### 0. Prerequisites
- Python 3.14; WSL2 + an NVIDIA GPU for the LLM server; Docker Desktop (optional)
- Keep secrets only in `.env`. Copy `.env.example` and fill it in. **`.env` is never committed.**
- Models are downloaded from Hugging Face on first run (bge-m3 is about 2 GB). Please check the license terms of models such as Gemma yourself.

### 1. Run locally (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python embed_chunks.py     # docs/ → chunks and embeddings in data/ (embeddings are not in the repository)
```
LLM server (inside WSL, `127.0.0.1:8765`):
```bash
# requirements-llm.txt is for WSL (includes the CUDA 12.8 build of torch)
python llm_server.py
```
Start chatting:
```powershell
.venv\Scripts\python chat.py
```
It also works without a database (logs go to the file only and `[DB 기록 실패]` — "DB write failed" — is printed). To turn DB logging off, set `DB_ENABLED = False` in `logger.py`.

### 2. Docker (retrieval, routing and logging in a container; the LLM server stays outside, in WSL)
```powershell
docker network create terra-net
docker run --name terra-mysql --env-file .env -p 127.0.0.1:3306:3306 -v terra-mysql-data:/var/lib/mysql -d mysql:8
docker network connect terra-net terra-mysql
# after running the "Create the database" SQL below
$env:HF_HUB_OFFLINE = "0"; docker compose run --rm app python chat.py   # first time only: downloads the model
docker compose run --rm app python chat.py                             # afterwards
```
(`HF_HUB_OFFLINE=1` is the default, to avoid a background thread that keeps the process from exiting once the model is cached.)

### Create the database (connect to MySQL as root)
```sql
CREATE DATABASE terra_brain CHARACTER SET utf8mb4;
USE terra_brain;
CREATE TABLE call_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    logged_at DATETIME,
    department VARCHAR(20),
    router_score FLOAT,
    retrieval_sec FLOAT,
    answer_sec FLOAT,
    fallback_used BOOLEAN,
    top1_score FLOAT,
    error BOOLEAN,
    question_len INT,
    source VARCHAR(60)
);
-- Application account: read and insert only (no delete, update or schema changes)
CREATE USER 'terra'@'%' IDENTIFIED BY '<a different password>';
GRANT SELECT, INSERT ON terra_brain.* TO 'terra'@'%';
```

### Evaluation and operations tools
```powershell
.venv\Scripts\python run_baseline.py logs\name.jsonl [questions-file]   # run a question set and collect logs (needs the LLM server)
.venv\Scripts\python summarize_logs.py logs\a.jsonl logs\b.jsonl        # comparison table of logs
.venv\Scripts\python detect_anomaly.py logs\a.jsonl logs\b.jsonl        # anomaly detection (demo)
.venv\Scripts\python import_logs_to_mysql.py logs\a.jsonl               # load a log file into the database
```

## Measured results

> All questions are **practice questions** written by hand during development, and there are few of them (22–32). Treat the numbers as trends, not statistical conclusions.
> Detailed tables: [EVAL_STAGE4.md](EVAL_STAGE4.md), [EVAL_STAGE5.md](EVAL_STAGE5.md) (in Korean)

| Item | Result |
|---|---|
| Router accuracy (22 documents, 5 departments, 24 questions) | Keyword router **7/24 (29%)** → embedding router **22/24 (92%)** |
| Growing from 22 to 57 documents and from 5 to 10 departments | Router accuracy 22/24 → **20/24** (accuracy dropped as the knowledge base grew) |
| Search-scope policy (22 questions) | Department-only 20/22, fallback (0.05) 22/22. The 0.05 threshold was tuned on the practice questions, so overfitting is a risk; I re-checked it: results are identical for 0.02–0.08, so it sits on a **plateau** |
| Latency (RTX 5080) | Retrieval 0.1–0.26 s on average, answer generation 6–10 s on average (longer answers take longer) |
| Before / after adding documents (10 "v2" questions) | Topics with no documents were honestly refused ("not answerable") → after adding documents, answered with sources. Multi-part questions still get only partial answers |

## Known limitations

- **Multi-part questions**: only 3 chunks are passed per question, so questions that ask for several things are answered partially.
- **Chunk-level retrieval misses**: the right document is found, but a different paragraph from it is ranked first (for example, a TCP question with no hint). Hybrid keyword + semantic search is a candidate fix.
- **Documents**: **some of the 62 documents were first drafted by AI and then reviewed by me.** With 4–9 documents per department the knowledge base is small.
- **Evaluation**: few questions, written during development; a fresh held-out set is needed. Some questions were used to guide document additions, so they are no longer a clean test set.
- **Out-of-scope questions**: the router always picks some department, so rejecting out-of-scope questions relies on the model's "not answerable" reply.
- **Anomaly detection**: a demo built on 60 log lines. There are no ground-truth labels, so precision and recall were not computed.
- **Security**: a threat map ([SECURITY.md](SECURITY.md)) exists, but it has not yet been tested with attack questions. Everything runs locally (127.0.0.1) with no authentication or rate limiting.
- **Tests**: only the stage-1 search-engine tests exist (`test_engine.py`, 14 tests, all passing). There are no automated tests yet for the router or the RAG flow.

## Roadmap

**Prototype (this repository)**: 1 search engine · 2 vector search · 3 RAG answers · 4 department routing · 5 operations and monitoring ✅ · 6 deployment (Docker ✅, AWS planned)

**Formal Terra Brain (planned)**
- Replace the internals with LangChain / LlamaIndex / Haystack and compare on the same documents and questions (code size, accuracy, speed)
- Hybrid search, reranking, query decomposition
- A sector layer plus a finance sector, FastAPI and a web UI, AWS deployment

Details: [ROADMAP.md](ROADMAP.md) (in Korean)

## Security and privacy principles

- The model server listens on `127.0.0.1` only. Secrets live only in `.env` and are never put in images or in the repository.
- Logs never store the question text (length only).
- The database account has read and insert permissions only (least privilege).

## Use of AI tools

During development I used an AI assistant (Claude) for explanations, hints, code review, some plumbing code and first drafts of documents. I designed the core logic (routing, retrieval and the answer flow) and wrote its main parts myself, with AI help on some of the implementation. Some of the documents in `docs/` were first drafted by AI and then reviewed by me.

## Repository layout

| Path | Contents |
|---|---|
| `terra_brain.py` | Department selection → retrieval → answer flow, and logging |
| `router.py`, `departments.py` | Router; per-department role prompts and common rules |
| `embed_chunks.py`, `chunker.py`, `loader.py` | Reading, chunking and embedding documents |
| `rag.py`, `llm_server.py` | LLM calls; the LLM server (FastAPI) |
| `chat.py` | Interactive entry point |
| `logger.py`, `db.py`, `import_logs_to_mysql.py` | Operations log and MySQL connection |
| `summarize_logs.py`, `detect_anomaly.py`, `run_baseline.py` | Aggregation, anomaly detection, evaluation runs |
| `docs/` | Knowledge base (documents per department) |
| `eval_questions*.json` | Evaluation questions |
| `Dockerfile`, `docker-compose.yml` | Container setup |
| `ROADMAP.md`, `SECURITY.md`, `EVAL_*.md`, `DOCS_PLAN.md` | Plan, threat map, evaluation records, document plan |
| `test_engine.py`, `test_docs/` | Stage-1 search-engine tests and the 5 documents they use |
| `searcher.py`, `engine.py`, etc. | The search-engine basics from stages 1–2 (keyword search and vector-search exercises) |

---

© 2026 StellarResident. All rights reserved.
The code, documents and diagrams in this repository may not be copied, redistributed or republished without the author's permission. (No license is granted at this time.)
