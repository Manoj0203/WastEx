# ♻️ WastEx — Industrial Waste-to-Resource Marketplace

[![Hackathon](https://img.shields.io/badge/Hackathon-TEJAS%202026%20%7C%20SASTRA-orange.svg)](https://www.sastra.edu/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19.2-61DAFB.svg)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-8.3-646CFF.svg)](https://vitejs.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Neon%20DB-336791.svg)](https://neon.tech/)
[![pgvector](https://img.shields.io/badge/Vector%20Search-pgvector-blueviolet.svg)](https://github.com/pgvector/pgvector)
[![Groq](https://img.shields.io/badge/Groq-Qwen%2027B-F55036.svg)](https://groq.com/)

> **TEJAS Hackathon Project** | Developed by students of **SASTRA Deemed University**

**WastEx** is an end-to-end, AI-powered industrial symbiosis marketplace designed to connect **industrial waste generators (sellers)** with **re-manufacturing facilities and recyclers (buyers)**. By leveraging semantic vector embeddings, LLM-driven technical feasibility analysis, and a 6-parameter multi-criteria matching engine, WastEx identifies circular recovery pathways and turns disposal costs into sustainable revenue streams.

---

## 📑 Table of Contents

- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Tech Stack](#-tech-stack)
- [Complete Project Structure](#-complete-project-structure)
- [Prerequisites](#-prerequisites)
- [Environment Configuration](#-environment-configuration)
- [Step-by-Step Running Guide](#-step-by-step-running-guide)
  - [1. Running the Backend (FastAPI)](#1-running-the-backend-fastapi)
  - [2. Running the Frontend (React + Vite)](#2-running-the-frontend-react--vite)
  - [3. Running Both (Dual Terminal Quick Reference)](#3-running-both-dual-terminal-quick-reference)
  - [4. Running Matching Engine Tests](#4-running-matching-engine-tests)
- [API Reference](#-api-reference)
- [The 4-Stage Matching Pipeline & Scoring Formula](#-the-4-stage-matching-pipeline--scoring-formula)
- [Knowledge Base Layer](#-knowledge-base-layer)
- [Production Deployment](#-production-deployment)
- [Meet the Team](#-meet-the-team)
- [License](#-license)

---

## 🌟 Key Features

- **Semantic Pathway Search:** Uses vector embeddings (`all-MiniLM-L6-v2`) via `pgvector` to identify the most suitable circular recovery processes for submitted industrial waste streams.
- **AI Feasibility Reasoning:** Employs Groq LLM (`qwen/qwen3.8-27b`) to analyze real-world constraints (contaminant thresholds, moisture percentages, physical volume) and rank pathways with a technical feasibility score.
- **4-Stage Dynamic Matching Engine:** Evaluates registered buyers across India through *Discovery*, *Technical Filtering*, *Multi-Parameter Scoring*, and *Ranked Recommendations*.
- **Interactive Route Map (`MatchMap`):** Renders dynamic geographical routes, markers, and logistics delivery arcs between seller generation hubs and buyer facilities.
- **Multi-Factor Scorecard:** Breaks down candidate matches into 6 quantitative dimensions: Net Profit, Transport Efficiency, Resource Compatibility, Capacity Fit, Proximity, and Environmental Tier.
- **Seller Submissions Portal & Archive:** Full lifecycle tracking of submitted waste listings and historical sold records.
- **Responsive Dark/Light UI:** Intuitive interface crafted with React 19 and custom theme styling.

---

## 🏗️ System Architecture

```
┌────────────────────────────────────────────────────────┐
│                   Vite + React 19 UI                   │
│      (Seller Intake, Interactive Map, Scorecards)      │
└───────────────────────────┬────────────────────────────┘
                            │ HTTP Requests
                            │ (JSON / REST API)
                            ▼
┌────────────────────────────────────────────────────────┐
│                   FastAPI Backend                      │
│             (Port 8000: CORS, Routes, ORM)             │
└───────────────┬────────────────────────┬───────────────┘
                │                        │
       Semantic │                        │ Dynamic
       Search & │                        │ Matching
       Reasoning│                        │ Engine
                ▼                        ▼
 ┌───────────────────────────┐  ┌───────────────────────────┐
 │         AI Layer          │  │      Matching Engine      │
 │ • Sentence-Transformers   │  │ • Haversine Geolocation   │
 │   ('all-MiniLM-L6-v2')    │  │ • Reject Filter Criteria  │
 │ • Groq LLM (Qwen 27B)     │  │ • 6-Factor Weighted Scorer│
 └──────────────┬────────────┘  └─────────────┬─────────────┘
                │                             │
                └──────────────┬──────────────┘
                               │
                               ▼
 ┌───────────────────────────────────────────────────────────┐
 │               PostgreSQL Database (Neon)                  │
 │  • pgvector: knowledge_seed (150 circular pathways)       │
 │  • seller_input & buyer_input tables                      │
 └───────────────────────────────────────────────────────────┘
```

---

## 🧰 Tech Stack

| Domain | Technology | Purpose |
|---|---|---|
| **Frontend UI** | **React 19**, **Vite 8**, **JSX** | High-performance interactive single-page web application |
| **Styling & Assets** | **CSS3 Variables**, **SVG Sprites** | Dynamic theme toggling (Light/Dark mode), vector icons |
| **Backend API** | **FastAPI**, **Uvicorn**, **Python 3.10+** | Asynchronous high-throughput REST API layer |
| **ORM & Database** | **SQLAlchemy**, **PostgreSQL (Neon)** | Relational data persistence with connection pooling |
| **Vector Engine** | **pgvector** | L2-distance high-dimensional embedding similarity search |
| **Embedding Model**| **Sentence-Transformers** (`all-MiniLM-L6-v2`) | Encodes waste descriptions into 384-dimensional vectors |
| **AI Reasoning** | **Groq API** (`qwen/qwen3.8-27b`) | Contextual technical feasibility explanations & suggestions |
| **Geo & Logistics**| **Haversine Geodesic Math** | Precise distance calculations across Indian industrial districts |
| **Code Quality** | **OxLint**, **Pytest** | Ultra-fast JS/React linting and automated Python test coverage |

---

## 📂 Complete Project Structure

```
WastEx/
│
├── .env.example                        # Example environment template
├── .gitignore                          # Root Git ignore rules
├── docker-compose.yml                  # Container orchestration specification
├── README.md                           # Main project documentation
│
├── backend/                            # 🐍 FastAPI Backend Layer
│   ├── .env                            # Local backend environment variables (excluded from Git)
│   ├── requirements.txt                # Python package dependencies
│   └── app/                            # Application package
│       ├── database.py                 # PostgreSQL connection pool & sessionmaker
│       ├── main.py                     # API routing, CORS, and endpoint orchestration
│       └── models.py                   # SQLAlchemy ORM models (KnowledgeSeed, SellerInput, BuyerInput)
│
├── frontend/                           # ⚛️ React 19 + Vite Frontend Layer
│   ├── .gitignore                      # Frontend-specific Git ignore rules
│   ├── .oxlintrc.json                  # OxLint rules & configuration
│   ├── index.html                      # Single page application HTML entry
│   ├── package.json                    # Node dependencies, scripts, and build configurations
│   ├── package-lock.json               # Deterministic npm package tree lockfile
│   ├── README.md                       # Frontend overview documentation
│   ├── vite.config.js                  # Vite configuration & React plugin setup
│   ├── public/                         # Public static web assets
│   │   ├── favicon.svg                 # Application favicon
│   │   ├── icons.svg                   # SVG symbol sprite sheet
│   │   ├── knowledge_seed.csv          # Client-accessible copy of pathway records
│   │   └── team/                       # Team member showcase photographs
│   │       ├── aravind.png
│   │       ├── krishna.png
│   │       ├── manoj.png
│   │       ├── sreesai.png
│   │       └── vishal.png
│   └── src/                            # Frontend React Source Code
│       ├── App.css                     # Primary UI stylesheet and theme rules
│       ├── App.jsx                     # Root React view router, dashboard & forms
│       ├── index.css                   # Core layout & typography reset
│       ├── main.jsx                    # React virtual DOM bootstrap entry
│       ├── MatchMap.jsx                # Interactive geographical logistics routing canvas
│       └── assets/                     # Bundled graphical components
│           ├── hero.png                # Hero section graphic
│           ├── react.svg               # React official logo
│           └── vite.svg                # Vite official logo
│
├── ai/                                 # 🧠 AI & LLM Inference Layer
│   ├── requirements.txt                # AI module Python dependencies
│   ├── ai_reasoning.py                 # Groq client integration for feasibility extraction
│   └── ai_search.py                    # Sentence-transformer embeddings & pgvector search
│
├── matching/                           # 🎯 4-Stage Dynamic Matching Engine
│   ├── __init__.py                     # Module interface exposing run_matching
│   ├── src/
│   │   ├── compatibility/
│   │   │   └── filter.py               # Rejection criteria & contamination filtering
│   │   ├── evaluator/
│   │   │   └── scorer.py               # 6-parameter normalized weighted scoring core
│   │   ├── industry_discovery/
│   │   │   ├── discovery.py            # Candidate buyer identification & retrieval
│   │   │   └── registry.py             # Pre-configured industrial buyer registry
│   │   ├── location/
│   │   │   ├── coordinates.py          # Indian industrial district geocoding dictionary
│   │   │   └── distance.py             # Haversine distance & transit cost calculations
│   │   ├── ranking/
│   │   │   └── ranker.py               # Multi-candidate sorting & scorecard generator
│   │   └── services/
│   │       └── match_service.py        # Master pipeline coordinator for run_matching
│   └── tests/
│       └── test_matching.py            # Comprehensive 4-stage pipeline Pytest suite
│
├── knowledge/                          # 📚 Domain Knowledge Base & Data Schemas
│   ├── README.md                       # Knowledge base overview & schema specifications
│   ├── knowledge_seed.csv              # 150 structured circular industrial recovery pathways
│   ├── industries/
│   │   └── power_plants.json           # Industry requirements schema
│   ├── pathways/
│   │   └── sawdust_pathway.json        # End-to-end transformation pathway schema
│   ├── processes/
│   │   └── drying_compression.json     # Technical process parameters schema
│   ├── resources/
│   │   └── biomass_pellets.json        # Recovered secondary raw material schema
│   └── wastes/
│       └── sawdust.json                # Primary waste feedstock property schema
│
└── docs/                               # 📖 Technical Documentation
    ├── architecture.md                 # System architecture overview
    ├── api.md                          # REST API endpoint reference
    ├── ai.md                           # AI reasoning & embedding implementation details
    ├── knowledge-base.md               # Knowledge base taxonomies & schemas
    └── scoring-model.md                # Mathematical derivation of match scoring
```

---

## 💻 Prerequisites

Ensure you have the following installed on your machine:
- **Node.js**: `v18.0.0` or higher ([Download Node.js](https://nodejs.org/))
- **npm**: `v9.0.0` or higher (bundled with Node.js)
- **Python**: `3.10` or higher ([Download Python](https://www.python.org/))
- **PostgreSQL Database** with `pgvector` enabled (Recommended: [Neon Serverless Postgres](https://neon.tech))
- **Groq API Key**: For LLM feasibility analysis ([Create free Groq key](https://console.groq.com))

---

## ⚙️ Environment Configuration

Create a file named `.env` in the `backend/` directory:

```env
DATABASE_URL="postgresql://<username>:<password>@<host>/<database>?sslmode=require"
GROQ_API_KEY="gsk_your_groq_api_key_here"
```

> **Note on Neon Connection:** The database engine in [backend/app/database.py](file:///m:/Hackathon/WastEx_Last/backend/app/database.py) includes `pool_pre_ping=True`, `pool_recycle=300`, and TCP keepalive settings configured for Neon's autosuspend sleep cycle.

---

## ▶️ Step-by-Step Running Guide

Follow these instructions to get the application up and running locally.

### 1. Running the Backend (FastAPI)

#### Step 1: Open Terminal & Navigate to `backend/`
```bash
cd backend
```

#### Step 2: Create a Python Virtual Environment
```bash
# Windows (PowerShell or Command Prompt)
python -m venv venv

# macOS / Linux
python3 -m venv venv
```

#### Step 3: Activate the Virtual Environment
- **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
  *(If execution policies block scripts, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)*

- **Windows (Command Prompt `cmd`):**
  ```cmd
  venv\Scripts\activate.bat
  ```

- **macOS / Linux (bash/zsh):**
  ```bash
  source venv/bin/activate
  ```

#### Step 4: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 5: Start the FastAPI Server
```bash
uvicorn app.main:app --reload --port 8000
```

- 🟢 **Backend Live:** `http://127.0.0.1:8000`
- 📘 **Interactive Swagger Docs:** `http://127.0.0.1:8000/docs`
- 📕 **ReDoc Specification:** `http://127.0.0.1:8000/redoc`

---

### 2. Running the Frontend (React + Vite)

#### Step 1: Open a **New Terminal** & Navigate to `frontend/`
```bash
cd frontend
```

#### Step 2: Install Node Modules
```bash
npm install
```

#### Step 3: Start the Vite Development Server
```bash
npm run dev
```

- 🟢 **Frontend Live:** `http://localhost:5173` (or the port specified by Vite in terminal output)
- Open `http://localhost:5173` in any modern web browser to access WastEx!

---

### 3. Running Both (Dual Terminal Quick Reference)

For normal development, keep **two terminals** open simultaneously:

| Terminal Window | Working Directory | Primary Execution Commands |
|---|---|---|
| **Terminal 1: Backend** | `backend/` | `venv\Scripts\activate`<br>`uvicorn app.main:app --reload --port 8000` |
| **Terminal 2: Frontend** | `frontend/` | `npm run dev` |

> ⚠️ **Important:** Launch the backend server **first** so that the frontend's API calls to `http://127.0.0.1:8000` resolve smoothly upon submission.

---

### 4. Running Matching Engine Tests

The matching engine contains a comprehensive Pytest test suite covering location geocoding, contamination filters, scoring math, and end-to-end pipeline execution:

```bash
# From the project root (with backend virtual environment activated):
python -m pytest matching/tests/test_matching.py -v
```

---

## 🔌 API Reference

### `POST /seller`
Submits an industrial waste listing, triggers semantic pathway retrieval via pgvector, runs Groq LLM technical feasibility reasoning, and executes the 4-stage matching engine across registered buyers.

**Query Parameters:**
| Parameter | Type | Required | Description | Example |
|---|---|:---:|---|---|
| `user_name` | `string` | Yes | Identifier of the submitting seller | `"sastra_textiles"` |
| `waste_type` | `string` | Yes | Primary waste material name | `"Sawdust"` |
| `quantity` | `float` | Yes | Volume/weight of waste batch | `5000` |
| `unit` | `string` | Yes | Unit of measurement | `"kg"` or `"tons"` |
| `moisture` | `float` | Yes | Moisture content percentage | `12.5` |
| `contaminants`| `string` | Yes | Known impurities or foreign materials | `"Low sawdust, no nails"` |
| `state` | `string` | Yes | State where waste is generated | `"Tamil Nadu"` |
| `district` | `string` | Yes | District / city of origin | `"Madurai"` |

**Sample Response:**
```json
{
  "status": "saved",
  "possible_pathways": [
    {
      "waste_input": "Sawdust",
      "recovered_resource": "Biomass Pellets",
      "required_process": "Drying and Compression",
      "est_value_per_ton": 120.0,
      "est_cost_per_ton": 20.0,
      "env_tier": "High",
      "reject_criteria": "Moisture > 25%; Glues",
      "transport_type": "Dry Bulk"
    }
  ],
  "reasoning": "Feasibility: 92%\nSawdust -> Drying and Compression -> Biomass Pellets (Value: ₹120/ton)\nNote: Ensure moisture is maintained under 15% prior to pelletization.",
  "matching": {
    "success": true,
    "top_recommendation": {
      "company_name": "EcoThermal Power Ltd",
      "industry": "Renewable Energy",
      "location_district": "Dindigul",
      "location_state": "Tamil Nadu",
      "overall_score": 88.4,
      "distance_km": 62.4,
      "net_profit_per_ton": 86.5,
      "transport_cost_per_ton": 13.5,
      "score_label": "Excellent Fit",
      "scores": {
        "profit": 86.5,
        "transport": 94.6,
        "environment": 100.0,
        "compatibility": 90.0,
        "quantity": 80.0,
        "distance": 87.5
      }
    },
    "ranked_list": [...]
  }
}
```

---

### `GET /seller`
Retrieves all historical submissions for a specific seller username.

**Query Parameters:**
| Parameter | Type | Required | Description |
|---|---|:---:|---|
| `user_name` | `string` | Yes | Username to filter submissions |

---

### `POST /buyer`
Registers a buyer facility into the matching pool.

**Query Parameters:**
| Parameter | Type | Required | Description |
|---|---|:---:|---|
| `company_name` | `string` | Yes | Industrial facility or buyer name |
| `industry` | `string` | Yes | Industrial sector |
| `target_waste_type` | `string` | Yes | Target resource or waste desired |
| `monthly_capacity` | `float` | Yes | Maximum intake capacity in tons/month |
| `max_distance_km` | `float` | Yes | Maximum sourcing radius in km |
| `buying_price_per_ton` | `float` | Yes | Offered procurement rate per ton |
| `strict_reject_criteria` | `string` | Yes | Disqualifying impurities |
| `location_state` | `string` | Yes | State of the buyer facility |
| `location_district` | `string` | Yes | District of the buyer facility |
| `sustainability_rating` | `float` | Yes | ESG rating (1.0 to 5.0) |

---

## 🧮 The 4-Stage Matching Pipeline & Scoring Formula

```
┌────────────────────────────────────────────────────────┐
│  Stage 1: DISCOVERY                                    │
│  Identifies registered and nearby candidate buyers     │
│  within the defined geographical search radius.        │
└───────────────────────────┬────────────────────────────┘
                            ▼
┌────────────────────────────────────────────────────────┐
│  Stage 2: TECHNICAL FILTERING                          │
│  Eliminates buyers whose reject criteria match the     │
│  seller's contaminant or moisture attributes.          │
└───────────────────────────┬────────────────────────────┘
                            ▼
┌────────────────────────────────────────────────────────┐
│  Stage 3: 6-PARAMETER SCORING                          │
│  Calculates normalized scores (0-100) across 6 axes.   │
└───────────────────────────┬────────────────────────────┘
                            ▼
┌────────────────────────────────────────────────────────┐
│  Stage 4: RANKING & EXPLANATION                        │
│  Orders candidates by aggregate score & packages       │
│  insights for frontend visualization.                  │
└────────────────────────────────────────────────────────┘
```

### The 6 Scoring Weights

$$\text{Overall Score} = \sum (W_i \times S_i)$$

| Weight | Dimension | Description |
|:---:|---|---|
| **30%** | **Net Profit Score** | Derived from candidate buyer price minus pathway processing and logistics transit costs. |
| **20%** | **Transport Score** | Cost efficiency of logistics delivery based on distance and material transport classification. |
| **20%** | **Compatibility Score** | Technical tolerance for moisture and impurity levels against buyer tolerances. |
| **15%** | **Quantity Fit Score** | Ratio of batch quantity generated against the buyer's monthly operating intake capacity. |
| **10%** | **Proximity Score** | Geodesic Haversine distance between seller district and buyer facility. |
| **5%** | **Environmental Tier** | Circular impact rating based on fossil fuel offset and material preservation (`High: 100`, `Medium: 60`, `Low: 25`). |

---

## 📚 Knowledge Base Layer

The knowledge base (`knowledge/knowledge_seed.csv`) contains **150 structured end-to-end industrial circular pathways** mapping raw waste to recovered secondary materials.

Each entry conforms to the schema definitions in `knowledge/`:
- **Wastes** (`knowledge/wastes/`): Primary input material characteristics, physical state, and hazards.
- **Processes** (`knowledge/processes/`): Mechanical, thermal, biological, and chemical transformation specifications.
- **Resources** (`knowledge/resources/`): Recovered high-value circular products.
- **Industries** (`knowledge/industries/`): Sectors utilizing secondary raw materials (Power, Cement, Agriculture, Metallurgy, Construction).
- **Pathways** (`knowledge/pathways/`): Complete economic cost/value, reject criteria, and environmental ratings.

---

## 📦 Production Deployment

### Building the Frontend
```bash
cd frontend
npm run build
```
The optimized production bundle will be generated in `frontend/dist/`.

### Serving the Backend in Production
```bash
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

---

### Core Responsibilities
- **Manoj N (AI & Feasibility):** LLM prompt engineering, Groq inference pipeline, feasibility scoring, and contextual pre-processing reasoning.
- **P Krishna Chetan (Knowledge & Data):** Industrial circular pathway taxonomy, dataset curation (150 pathways), property schemas, and knowledge contracts.
- **Aravint K R (Dynamic Matching & Evaluation):** Multi-stage matching architecture, geocoding & Haversine distance, reject filtering, and 6-parameter scoring math.
- **Vishal V S (Backend & Infrastructure):** FastAPI architecture, PostgreSQL + pgvector integration, connection pooling, and cross-service orchestration.
- **Veda Sree Sai (Frontend / UI):** React 19 interface, interactive logistics map visualization (`MatchMap`), dashboard analytics, and responsiveness.

---

## 📄 License

This repository is maintained for the **TEJAS Hackathon** at **SASTRA Deemed University**. All rights reserved by the respective contributors.
