# team-scheduler

Team availability scheduling

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, pydantic

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t team-scheduler .
docker run -p 8000:8000 team-scheduler
```
