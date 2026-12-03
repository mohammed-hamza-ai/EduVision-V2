# EduVision V2 — Frontend

The frontend application for **EduVision V2**, an AI-powered learning environment that combines document-grounded knowledge retrieval with conversational AI and branching conversations.

Built using React, TypeScript and Vite, the frontend provides the interface through which users interact with EduVision's conversation management, knowledge sources and contextual learning resources.

## Technology Stack

| Technology | Purpose |
|---|---|
| React 19 | Component-based user interface |
| TypeScript | Type safety and application structure |
| Vite | Development server and build tooling |
| React Router | Routing support |
| Google OAuth | User authentication |
| Lucide React | Interface icons |
| CSS | Application styling |

## Features

### 1. Authentication
- Google OAuth-based login.
- JWT-based authentication with the backend.
- Authentication state management.

### 2. Conversation Management
- Create and manage multiple conversations.
- Switch between existing conversations.
- Delete conversations.
- Maintain conversation-specific message history.

### 3. Conversation Branching
- View available conversation branches.
- Fork conversations to explore alternative directions.
- Switch between branches.
- Retrieve branch-specific message history.

### 4. Knowledge Sources
- Upload PDF documents.
- View available documents.
- Associate selected documents with conversations.
- Remove documents.

### 5. Contextual Learning Resources
- Display images extracted from PDF documents.
- Retrieve relevant web images.
- Retrieve animation-related resources.
- Present supporting resources alongside conversations.

## Project Structure

```text
frontend/
│
├── public/
│
├── src/
│   ├── api/
│   │   ├── authApi.ts
│   │   ├── branchApi.ts
│   │   ├── chatApi.ts
│   │   ├── conversationApi.ts
│   │   └── knowledgeApi.ts
│   │
│   ├── components/
│   │   ├── BranchPanel.tsx
│   │   ├── ChatInput.tsx
│   │   ├── ChatMessage.tsx
│   │   ├── MediaPanel.tsx
│   │   ├── Sidebar.tsx
│   │   └── SourcePanel.tsx
│   │
│   ├── hooks/
│   │   └── useAuth.ts
│   │
│   ├── pages/
│   │   ├── ChatPage.tsx
│   │   └── LoginPage.tsx
│   │
│   ├── styles/
│   │   └── global.css
│   │
│   ├── types/
│   │
│   ├── App.tsx
│   ├── main.tsx
│   └── config.ts
│
├── index.html
├── package.json
├── tsconfig.json
└── vite.config.ts
```

### Architectural Organisation

The frontend follows a modular structure:

- **API Layer:** Handles communication with backend endpoints.
- **Components:** Contains reusable interface elements.
- **Pages:** Organises the primary application screens.
- **Hooks:** Manages reusable application logic, including authentication.
- **Types:** Defines TypeScript interfaces and data structures.
- **Styles:** Contains application-wide styling.

## Getting Started

### Prerequisites

- Node.js
- npm
- A running EduVision V2 backend
- Google OAuth Client ID

### 1. Navigate to the frontend

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Configure environment variables

Create a `.env` file inside the `frontend/` directory:

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_GOOGLE_CLIENT_ID=your_google_client_id
```

Replace the values with your actual backend URL and Google OAuth Client ID.

The Google OAuth configuration must include the frontend origin in its authorised JavaScript origins.

### 4. Start the development server

```bash
npm run dev
```

Vite will display the local development URL, typically:

```text
http://localhost:5173
```

## Available Scripts

| Command | Description |
|---|---|
| `npm run dev` | Starts the development server |
| `npm run build` | Performs TypeScript checks and creates a production build |
| `npm run lint` | Runs ESLint |
| `npm run preview` | Previews the production build locally |

## Backend Integration

The frontend communicates with the EduVision V2 FastAPI backend through its API layer.

The API modules are organised by responsibility:

| Module | Responsibility |
|---|---|
| `authApi.ts` | Google authentication |
| `chatApi.ts` | Chat message requests |
| `conversationApi.ts` | Conversation management |
| `branchApi.ts` | Branch management and history |
| `knowledgeApi.ts` | Document management and resource retrieval |

The backend API URL is configured through `VITE_API_BASE_URL`.

## Related Documentation

- [Main Project Documentation](../README.md)
- [Architecture Diagram](../architecture/architecture.png)
- [Editable Architecture Diagram](../architecture/architecture.excalidraw)

---

**EduVision V2**  
An AI-powered environment for contextual and exploratory learning.