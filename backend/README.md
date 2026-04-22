# Backend

## Run
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload
```

## Migrations
```bash
cd backend
alembic upgrade head
```
