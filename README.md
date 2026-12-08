# EduVision V2
### An AI-powered learning environment with contextual knowledge retrieval and branching conversations.

EduVision V2 is an AI-powered learning platform designed to make interactions with educational material more contextual, interactive and adaptable.

The platform combines conversational AI, Retrieval-Augmented Generation (RAG), document processing and conversation management to create a learning environment where users can interact with their uploaded study material rather than simply retrieve isolated answers.

Unlike conventional chat interfaces, EduVision introduces **conversation branching**, allowing users to explore different lines of reasoning without losing their original conversation.

---


## Achievements & Recognition

**Student Project Programme (SPP) 2026 — Selected Project**

EduVision was selected for the Student Project Programme (SPP), among 427 projects from across Karnataka. The project progressed to the demonstration phase and was presented at the SPP event in Mandya, Karnataka, in 2026.

## Key Features

### 1. Context-Aware Conversations
- Conversational interface powered by Google's Gemini models.
- Contextual prompt construction using conversation history.
- Modular AI orchestration and LLM integration.
- Separation of AI execution from conversation management.

### 2. Conversation Management and Branching
- Create and manage multiple conversations.
- Fork conversations to explore alternative lines of reasoning.
- Switch between conversation branches.
- Maintain a shared message graph.
- Preserve independent conversation paths after branching.

### 3. Retrieval-Augmented Generation (RAG)
- Upload educational PDF documents.
- Extract and process document content.
- Divide content into smaller, meaningful chunks.
- Enrich chunks with generated summaries and keywords.
- Generate embeddings using BGE.
- Store and retrieve knowledge using ChromaDB.
- Retrieve relevant document context for AI responses.

### 4. Contextual Learning Resources
- Image retrieval and integration.
- Web-based image retrieval.
- Animation and video-related resource retrieval.
- Contextual knowledge presentation through the frontend.

---

## Architecture

EduVision follows a modular architecture that separates user interaction, conversation management, AI execution, knowledge processing and infrastructure.

The architecture is designed to keep individual components independent, making it easier to extend the system without tightly coupling the entire application.

### System Architecture

The following diagram illustrates the overall system design, including the conversation lifecycle, AI execution, RAG ingestion and the planned memory architecture.

![EduVision Architecture](architecture/architecture.png)

[View / Download Editable Excalidraw Diagram](architecture/architecture.excalidraw)


### Architectural Components

| Component | Responsibility |
|---|---|
| React Frontend | User interface and interaction |
| FastAPI Backend | API layer and request handling |
| Conversation Service | Conversation lifecycle and coordination |
| Branch Manager | Conversation branching and branch management |
| Message Service | Message creation and graph traversal |
| AI Orchestrator | Coordinates AI execution |
| Prompt Builder | Constructs contextual prompts |
| LLM Gateway | Handles communication with language models |
| Knowledge Service | Document ingestion and knowledge retrieval |
| Vector Store | Stores and retrieves document embeddings |
| Embedding Gateway | Provides embedding generation |

### Design Decisions

**Separation of concerns**

Conversation management, AI orchestration and knowledge processing are maintained as separate responsibilities.

**Branch-based conversations**

Instead of treating conversations as strictly linear histories, EduVision uses a shared message graph. This allows users to explore alternative directions while retaining previous discussion paths.

**LLM abstraction**

The LLM Gateway separates model communication from the rest of the application, making it easier to change or extend model integrations.

**Modular retrieval pipeline**

Document parsing, chunking, enrichment, embedding and retrieval are handled through separate components.

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI |
| Language Models | Google Gemini |
| Embeddings | BAAI BGE |
| Vector Database | ChromaDB |
| Document Processing | PyMuPDF |
| Data Validation | Pydantic |
| Authentication | Google OAuth, JWT |
| Database | SQLite |
| API Server | Uvicorn |

---

## Project Structure

```text
EduVision-V2/
│
├── architecture/
│
├── backend/
│   └── app/
│       ├── ai/
│       │   ├── orchestrator.py
│       │   └── prompt_builder.py
│       │
│       ├── auth/
│       │   ├── api/
│       │   ├── dependencies/
│       │   ├── models/
│       │   ├── services/
│       │   └── utils/
│       │
│       ├── conversation/
│       │   ├── api/
│       │   ├── models/
│       │   ├── schemas/
│       │   ├── services/
│       │   └── storage/
│       │
│       ├── infrastructure/
│       │   ├── database/
│       │   ├── embeddings/
│       │   ├── image_search/
│       │   ├── llm/
│       │   ├── vector_db/
│       │   └── video_search/
│       │
│       ├── knowledge/
│       │   ├── api/
│       │   ├── builders/
│       │   ├── chunkers/
│       │   ├── embedders/
│       │   ├── enrichers/
│       │   ├── extractors/
│       │   ├── parsers/
│       │   ├── processors/
│       │   ├── retrievers/
│       │   └── services/
│       │
│       ├── memory/
│       │
│       ├── users/
│       │
│       ├── core/
│       └── main.py
│
├── frontend/
│   └── src/
│       ├── api/
│       ├── components/
│       ├── hooks/
│       ├── pages/
│       ├── styles/
│       └── types/
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js and npm
- Git
- Google Gemini API key
- Google OAuth credentials

### 1. Clone the Repository

```bash
git clone https://github.com/mohammed-hamza-ai/EduVision-V2.git
cd EduVision-V2
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the project root.

Configure the following variables:

```env
# Gemini
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_gemini_model

# Search APIs
SERP_API_KEY=your_serpapi_key
YOUTUBE_API_KEY=your_youtube_api_key

# Google Authentication
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

# JWT
JWT_SECRET=replace_with_a_random_secret_at_least_32_characters

# Application
DEBUG=False

# Database
CHROMA_DB_PATH=./database/chroma_db
MEMORY_DB_PATH=./database/memory_db

# Frontend
FRONTEND_ORIGINS=http://localhost:5174

# Admin
ADMIN_EMAILS=admin@example.com

# Usage Limits
GEMINI_USER_LIMIT=50
YOUTUBE_USER_LIMIT=50
PDF_USER_LIMIT=2
```

Add your own credentials. Never commit API keys, OAuth secrets or other sensitive configuration.

### 4. Start the Backend

```bash
cd backend
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://localhost:8000
```

FastAPI documentation:

```text
http://localhost:8000/docs
```

### 5. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside the frontend directory:

```env
VITE_GOOGLE_CLIENT_ID=your_google_client_id

VITE_API_BASE_URL=http://localhost:8001

VITE_FRONTEND_URL=http://localhost:5174
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

---

## Current Development Status

EduVision V2 is being developed incrementally, with a focus on modular architecture and extensibility.

| Feature | Status |
|---|---|
| React frontend | Implemented |
| FastAPI backend | Implemented |
| Google authentication | Implemented |
| Multiple conversations | Implemented |
| Conversation branching | Implemented |
| Shared message graph | Implemented |
| AI orchestration | Implemented |
| Contextual prompt construction | Implemented |
| PDF ingestion | Implemented |
| Document chunking | Implemented |
| Summary and keyword enrichment | Implemented |
| Embedding generation | Implemented |
| ChromaDB integration | Implemented |
| Knowledge retrieval | Implemented |
| Image and animation retrieval components | Implemented |
| Hierarchical memory | Planned |
| DOCX parsing | Planned |

*Implementation status describes the current development state; individual components may still require further testing and refinement.*

---

## Roadmap

### 1. Context and Memory
- Complete hierarchical memory architecture.
- Integrate memory creation and retrieval into conversation execution.
- Improve long-term contextual understanding.

### 2. Knowledge Processing
- Extend document format support.
- Improve document structure extraction.
- Improve retrieval quality and relevance.
- Explore advanced retrieval strategies and reranking.

### 3. AI Capabilities
- Expand tool integration.
- Improve orchestration and execution workflows.
- Explore agent-based workflows.
- Improve response latency and contextual efficiency.

### 4. Evaluation
- Evaluate retrieval quality.
- Measure response relevance and contextual accuracy.
- Test conversation branching and context preservation.
- Evaluate system performance and reliability.

---

## Project Philosophy

EduVision is built around the idea that learning should be an interactive process.

Educational material provides the knowledge, but learners need ways to explore, question, connect and revisit that knowledge.

The project aims to bring these capabilities together through contextual AI, structured knowledge retrieval and flexible conversations.


