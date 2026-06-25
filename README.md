# Dish Management Dashboard

A full-stack solution to manage and display dish information with a database, REST API, and a real-time front-end dashboard.

![Tech Stack](https://img.shields.io/badge/Backend-FastAPI-009688?style=flat-square)
![Tech Stack](https://img.shields.io/badge/Database-MySQL-4479A1?style=flat-square)
![Tech Stack](https://img.shields.io/badge/Frontend-Next.js_15-000000?style=flat-square)
![Tech Stack](https://img.shields.io/badge/Styling-Tailwind_CSS-06B6D4?style=flat-square)

---

## Architecture

```
┌───────────────────┐    REST API     ┌──────────────────┐     SQL      ┌──────────┐
│   Next.js 15      │ ◄────────────► │    FastAPI        │ ◄──────────► │  MySQL   │
│  + Tailwind CSS   │   Port 3000    │  + SQLAlchemy     │   Port 3306  │ dishes_db│
│   (Frontend)      │                │   (Backend)       │              │          │
└───────┬───────────┘                └────────┬──────────┘              └──────────┘
        │                                     │
        └─────── WebSocket (ws://localhost:8000/api/ws) ──────┘
              Real-time dish status broadcasts
```

## Features

### 1. Database
- MySQL database with `dishes` table
- Schema: `dishId` (PK), `dishName`, `imageUrl`, `isPublished`
- Auto-seeded with 30 dishes on first startup

### 2. REST API
- `GET /api/dishes` — Fetch all dishes
- `PATCH /api/dishes/{dishId}/toggle` — Toggle `isPublished` status
- Swagger docs at `/docs`

### 3. Frontend Dashboard
- Responsive grid of dish cards with images
- Toggle switch to publish/unpublish dishes
- Search bar and filter tabs (All / Published / Unpublished)
- Real-time stats (Total, Published, Unpublished counts)
- Dark theme with glassmorphism design

### 4. Real-Time Updates (Bonus)
- WebSocket connection between frontend and backend
- Changes made via API (Swagger, curl, etc.) reflect instantly on the dashboard
- Flash animation + toast notification on live updates
- Auto-reconnect on connection drop

---

## Database Schema

| Column       | Type         | Description               |
|-------------|-------------|---------------------------|
| `dishId`    | INT (PK)    | Unique identifier         |
| `dishName`  | VARCHAR(255)| Name of the dish          |
| `imageUrl`  | VARCHAR(500)| URL to dish image         |
| `isPublished`| BOOLEAN    | Published status          |

---

## Setup Instructions

### Prerequisites
- **Python 3.10+**
- **Node.js 18+** and npm
- **MySQL 8.0+** running locally

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure .env (edit with your MySQL credentials)
# DB_HOST=127.0.0.1
# DB_PORT=3306
# DB_USER=root
# DB_PASSWORD=your_password
# DB_NAME=dishes_db

# Start the server
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.
Swagger UI at `http://localhost:8000/docs`.

> The database and tables are created automatically on startup.
> 30 dishes are seeded automatically if the table is empty.

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The dashboard will be available at `http://localhost:3000`.

---

## API Endpoints

| Method   | Endpoint                       | Description                     |
|----------|-------------------------------|---------------------------------|
| `GET`    | `/api/dishes`                 | Fetch all dishes                |
| `PATCH`  | `/api/dishes/{dishId}/toggle` | Toggle isPublished status       |
| `WS`     | `/api/ws`                     | WebSocket for real-time updates |
| `GET`    | `/health`                     | Health check                    |
| `GET`    | `/docs`                       | Swagger API docs                |

---

## Testing Real-Time Updates

1. Open the dashboard at `http://localhost:3000`
2. In another tab, open Swagger UI at `http://localhost:8000/docs`
3. Use the `PATCH /api/dishes/{dishId}/toggle` endpoint to toggle a dish
4. Watch the dashboard update in real-time with a flash animation and toast notification

---

## Tech Stack

| Component  | Technology                              |
|-----------|----------------------------------------|
| Backend   | Python 3.10+, FastAPI, SQLAlchemy 2.0  |
| Database  | MySQL 8.0                               |
| Frontend  | Next.js 15, React 19, TypeScript       |
| Styling   | Tailwind CSS v4 + Custom CSS           |
| Real-Time | WebSockets (native)                     |

---

## Directory Structure

```
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py           # FastAPI entry point + lifespan
│   │   ├── config.py         # pydantic-settings config
│   │   ├── database.py       # SQLAlchemy engine & session
│   │   ├── seed.py           # 30 dishes seed data
│   │   ├── models/
│   │   │   └── dish.py       # Dish SQLAlchemy model
│   │   ├── schemas/
│   │   │   └── dish.py       # Pydantic request/response schemas
│   │   └── api/
│   │       └── dishes.py     # REST + WebSocket router
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx    # Root layout
│   │   │   ├── page.tsx      # Dashboard page
│   │   │   └── globals.css   # Design system
│   │   ├── lib/
│   │   │   └── api.ts        # API client
│   │   └── types/
│   │       └── index.ts      # TypeScript types
│   ├── package.json
│   └── next.config.ts
└── README.md
```
