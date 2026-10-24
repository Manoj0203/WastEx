# ♻️ WastEx — Industrial Waste-to-Resource Marketplace
> **TEJAS Hackathon Project** | SASTRA Deemed University
WastEx is an AI-powered platform that connects **industrial waste sellers** with **potential buyers** by finding the best recycling pathways, scoring compatibility, and matching them intelligently — turning waste into revenue.
---
## 🏗️ Architecture
```
┌─────────────┐       ┌──────────────────┐       ┌──────────────────┐
│   Frontend   │──────▶│   Backend (API)  │──────▶│  PostgreSQL +    │
│  React/Vite  │◀──────│  FastAPI/Uvicorn │◀──────│  pgvector (Neon) │
└─────────────┘       └────────┬─────────┘       └──────────────────┘
                               │
                 ┌─────────────┼─────────────┐
                 ▼             ▼             ▼
          ┌───────────┐ ┌───────────┐ ┌───────────────┐
          │  AI Layer  │ │ Matching  │ │  Knowledge    │
          │ Groq LLM + │ │  Engine   │ │  Base (150    │
          │ Embeddings │ │ (Scoring) │ │  pathways)    │
          └───────────┘ └───────────┘ └───────────────┘
```
---
## 🧰 Tech Stack
| Layer         | Technology                                      |
| ------------- | ----------------------------------------------- |
| **Frontend**  | React 19, Vite 8, JSX                           |
| **Backend**   | Python, FastAPI, Uvicorn, SQLAlchemy             |
| **Database**  | PostgreSQL (Neon) with pgvector extension        |
| **AI**        | Groq API (Qwen 27B), Sentence-Transformers      |
| **Matching**  | Custom scoring engine (distance, profit, compat) |
| **Knowledge** | 150 pre-seeded waste-to-resource pathways (CSV)  |
---
## 📂 Project Structure
```
WastEx/
├── frontend/                  # React + Vite frontend
│   ├── src/
│   │   ├── App.jsx            # Main application component
│   │   ├── MatchMap.jsx       # Map visualization component
│   │   ├── App.css            # Styles
│   │   └── main.jsx           # Entry point
│   ├── package.json
│   └── vite.config.js
│
├── backend/                   # FastAPI backend
