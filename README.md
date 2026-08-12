# EduVision V2

1. Run backend

From project root:

cd /workspaces/EduVision-V2/backend

source .env

cd ..

source .venv/bin/activate

uvicorn app.main:app --host 0.0.0.0 --port 8001

In a separate terminal, make backend public:

gh codespace ports visibility 8001:public -c "$CODESPACE_NAME"
2. Run frontend

In another terminal:

cd /workspaces/EduVision-V2/frontend

npm install

npm run dev -- --host 0.0.0.0 --port 5174

Then make frontend public:

gh codespace ports visibility 5174:public -c "$CODESPACE_NAME"

Open:

https://opulent-space-system-q75q9jx67xvwc9qqr-5173.app.github.dev
If authentication fails

Open browser DevTools → Console and run these two commands:

localStorage.clear();

Then:

location.reload();

After reload, Sign in with Google again.


cd

fuser -k 8000/tcp

EduVision V2 is a modular AI-powered learning platform designed to provide intelligent educational assistance through conversational AI, Retrieval-Augmented Generation (RAG), hierarchical long-term memory, and specialized educational tools.

This repository currently contains the backend foundation (Sprint 1).

---

## Sprint 1 Features

- FastAPI backend setup
- Gemini API integration
- Modular architecture
- AI Orchestrator
- Prompt Builder
- LLM Gateway
- Conversation Service
- Request/Response validation using Pydantic
- Centralized configuration management
- Application logging
- Interactive API documentation (Swagger)

---

## Project Structure

```text
backend_app/
│
├── api/                # API endpoints
├── agents/             # AI orchestration logic
├── core/               # Core components (config, logger, prompt builder, LLM gateway)
├── schemas/            # Request and response schemas
├── services/           # Business logic
└── main.py             # Application entry point
```

---

## Technology Stack

- Python 3.12+
- FastAPI
- Google Gemini API
- Pydantic
- Uvicorn
- python-dotenv

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd eduvision-v2
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-2.5-flash-lite
```

---

## Running the Application

```bash
uvicorn backend_app.main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## Current Request Flow

```
User
   │
   ▼
FastAPI API
   │
   ▼
Conversation Service
   │
   ▼
AI Orchestrator
   │
   ▼
Prompt Builder
   │
   ▼
LLM Gateway
   │
   ▼
Gemini API
   │
   ▼
Response
```

---

## Roadmap

### Sprint 1 ✅
- Backend architecture
- Gemini integration
- AI Orchestrator
- Prompt Builder
- Conversation Service
- Logging
- Configuration management

### Sprint 2
- Conversation management
- Branch management
- Conversation persistence
- Message models

### Sprint 3
- Retrieval-Augmented Generation (RAG)

### Sprint 4
- Hierarchical memory system

### Sprint 5
- Educational AI tools
- Quiz generation
- Roadmap generation
- Translation
- Image and animation retrieval

---

## License

This project is currently under development.