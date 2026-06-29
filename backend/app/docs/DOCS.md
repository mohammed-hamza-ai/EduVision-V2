# EduVision V2

> **Sprint 2 — Conversation Management Architecture**

---

# Overview

EduVision V2 introduces a modular conversation management system that supports multiple conversations, conversation branching, and a shared message graph. The architecture is designed to remain independent of the underlying LLM, persistence layer, memory system, and retrieval pipeline, allowing future features to be integrated without major refactoring.

---

# Objectives

* Support multiple conversations.
* Support conversation branching.
* Maintain a shared message graph.
* Decouple AI execution from business logic.
* Prepare the architecture for RAG, hierarchical memory, and tool usage.
* Maintain clean separation of responsibilities.

---

# Core Philosophy

* A **Conversation** represents a collection of related ideas.
* A **Branch** represents one independent line of reasoning.
* A **Message** represents a single interaction.
* Messages form a **graph**, not a linear chat history.
* Every branch evolves independently after a fork.
* Services own business logic.
* Models only represent data.

---

# High-Level Architecture

```text
Conversation
│
├── Branch A
│      ├── Message Graph
│      ├── Memory Context (Future)
│      ├── Knowledge Context (Future)
│      └── Tool Context (Future)
│
├── Branch B
│
└── Branch C
```

---

# Domain Models

## Conversation

### Responsibilities

* Store conversation metadata
* Store conversation title
* Track all branches
* Track active branch
* Store timestamps

### Must NOT

* Store message history
* Execute AI
* Retrieve memory
* Retrieve knowledge
* Persist itself

---

## Branch

### Responsibilities

* Store branch metadata
* Track parent branch
* Store fork point
* Track head message

### Future Responsibilities

* Memory reference
* Knowledge reference
* Tool context
* Branch summary

### Must NOT

* Execute AI
* Manage messages
* Persist itself

---

## Message

### Responsibilities

* Store content
* Store role
* Store timestamp
* Store parent message
* Store branch reference

### Future Responsibilities

* Tool outputs
* Embedding reference
* Metadata
* Importance score

### Must NOT

* Retrieve history
* Manage conversations
* Execute AI

---

# Services

## Conversation Store

Responsible for persistence.

### Responsibilities

* Save conversations
* Retrieve conversations
* Update conversations
* Delete conversations

---

## Conversation Service

Coordinates the conversation lifecycle.

### Responsibilities

* Create conversation
* Retrieve conversation
* Delete conversation
* Process user messages
* Coordinate services

---

## Branch Manager

Responsible for branch lifecycle.

### Responsibilities

* Create main branch
* Fork branch
* Switch active branch
* Retrieve active branch

---

## Message Service

Responsible for the message graph.

### Responsibilities

* Add messages
* Retrieve branch history
* Traverse message graph
* Update branch head

---

# Conversation Processing Pipeline

```text
User Message
      │
      ▼
Conversation Service
      │
      ▼
Message Service
(Add User Message)
      │
      ▼
Retrieve Branch History
      │
      ▼
Prompt Builder
      │
      ▼
AI Orchestrator
      │
      ▼
LLM Gateway
      │
      ▼
Assistant Response
      │
      ▼
Message Service
(Add Assistant Message)
      │
      ▼
Conversation Store
```

---

# Branching Workflow

```text
Conversation
      │
      ▼
Parent Branch
      │
      ▼
Select Fork Message
      │
      ▼
Create New Branch
      │
      ▼
Set Head Message
      │
      ▼
Switch Active Branch
```

---

# API Endpoints

## Conversation

| Method | Endpoint             | Description           |
| ------ | -------------------- | --------------------- |
| POST   | `/conversation`      | Create conversation   |
| GET    | `/conversation/{id}` | Retrieve conversation |
| DELETE | `/conversation/{id}` | Delete conversation   |

---

## Branches

| Method | Endpoint                    | Description          |
| ------ | --------------------------- | -------------------- |
| POST   | `/conversation/{id}/fork`   | Fork branch          |
| POST   | `/conversation/{id}/switch` | Switch active branch |

---

## Chat

| Method | Endpoint | Description            |
| ------ | -------- | ---------------------- |
| POST   | `/chat`  | Process a user message |

---

# Exception Handling

EduVision uses a custom `EduVisionError` exception for application-level errors.

A global exception handler converts these exceptions into appropriate HTTP responses.

Examples include:

* Conversation not found
* Branch not found
* Message not found
* Message graph corruption

---

# Dependency Rules

```text
API
 │
 ▼
Conversation Service
 │
 ▼
Branch Manager
 │
 ▼
Message Service
 │
 ▼
Conversation Store
```

No layer may bypass the layer directly below it.

---

# Project Structure

```text
app/
│
├── api/
│   ├── chat.py
│   └── conversation.py
│
├── agents/
│   └── orchestrator_agent.py
│
├── core/
│   ├── config.py
│   ├── exceptions.py
│   ├── llm_gateway.py
│   ├── logger.py
│   └── prompt_builder.py
│
├── models/
│   ├── branch.py
│   ├── conversation.py
│   └── message.py
│
├── schemas/
│   ├── chat.py
│   └── conversation.py
│
├── services/
│   ├── branch_manager.py
│   ├── conversation_service.py
│   └── message_service.py
│
└── storage/
    └── conversation_store.py
```

---

# Future Roadmap

## Sprint 3

* Retrieval-Augmented Generation (RAG)

## Sprint 4

* Hierarchical Memory
* Memory Retrieval
* Memory Pipeline

## Sprint 5

* Tool Execution
* Quiz Generation
* Roadmap Generation
* Image Retrieval
* Translation

---

# Design Principles

* Single Responsibility Principle
* Modular architecture
* Shared message graph
* Independent branch execution
* Service-oriented business logic
* Storage-independent domain model
* LLM-independent architecture
* Extensible design for future AI capabilities
