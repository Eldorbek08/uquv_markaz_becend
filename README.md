# Edumaster CRM (Backend)

**Generated:** 2025-08-20

## Quick Start

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Update DATABASE_URL if using Postgres; otherwise keep empty to use SQLite fallback

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### API Docs
- OpenAPI schema: `/api/schema/`
- Swagger UI: `/api/docs/`
- Redoc: `/api/redoc/`

### Seed demo
```bash
python scripts/seed_demo.py
```

### Celery (optional)
```bash
celery -A config worker -l info
```
