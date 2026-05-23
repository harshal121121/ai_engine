# AI Engine Setup (Short Version)

## Tech Stack

* Python
* Ollama
* Phi3
* ChromaDB
* PostgreSQL
* LangChain

---

# Folder Structure

ai_engine/
│
├── app.py
├── .env
├── requirements.txt
├── reports/
├── vector_db/
├── rag_knowledge/
├── rag/
├── prompts/
├── services/
└── engine/

---

# Step 1 — Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

# Step 2 — Install Requirements

Create `requirements.txt`

```txt
langchain
langchain-community
langchain-chroma
langchain-huggingface
chromadb
sentence-transformers
ollama
psycopg2
python-dotenv
torch
```

Install:

```bash
pip install -r requirements.txt
```

---

# Step 3 — Install Ollama

Download:
[https://ollama.com/download](https://ollama.com/download)

Verify:

```bash
ollama --version
```

---

# Step 4 — Download Phi3

```bash
ollama pull phi3
```

Test:

```bash
ollama run phi3
```

Exit:

```bash
/bye
```

---

# Step 5 — PostgreSQL Setup

Install PostgreSQL 16.

Password:

```text
YOUR_DB_PASSWORD
```

Port:

```text
5432
```

---

# Step 6 — Create Database

Database Name:

```text
coverage_ai_db
```

---

# Step 7 — Create Tables

## raw_analysis

```sql
CREATE TABLE raw_analysis (
    id BIGSERIAL PRIMARY KEY,
    repo_name VARCHAR(255),
    build_number INT,
    overall_coverage FLOAT,
    line_coverage FLOAT,
    branch_coverage FLOAT,
    bugs INT,
    vulnerabilities INT,
    code_smells INT
);
```

## ai_analysis

```sql
CREATE TABLE ai_analysis (
    id BIGSERIAL PRIMARY KEY,
    repo_name VARCHAR(255),
    build_number INT,
    risk_score FLOAT,
    risk_level VARCHAR(50),
    ai_analysis TEXT,
    ai_suggestions TEXT
);
```

---

# Step 8 — Configure .env

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=coverage_ai_db
DB_USER=postgres
DB_PASSWORD=postgres123

OLLAMA_MODEL=phi3
OLLAMA_BASE_URL=http://localhost:11434

VECTOR_DB_PATH=vector_db
REPORT_PATH=reports/unified_master_report.json
```

---

# Step 9 — Update .gitignore

```text
.env
venv/
__pycache__/
```

---

# Step 10 — Add RAG Knowledge

Add:

* OWASP Rules
* Security Rules
* Coverage Rules
* Testing Rules

inside:

```text
rag_knowledge/
```

---

# Step 11 — Create Vector Database

```bash
python rag/create_vector_db.py
```

---

# Step 12 — Run AI Engine

```bash
python app.py
```

---

# Main Flow

Jenkins JSON
↓
RAG Retrieval
↓
Phi3 Analysis
↓
PostgreSQL Storage
↓
Frontend Dashboard
