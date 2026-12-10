# Paper

Run from the project root.

```sh
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Visit http://127.0.0.1:8000/docs for API docs and
http://127.0.0.1:8000/health for the health endpoint.

The default database is SQLite at `paper.db`. Set `DATABASE_URL` to override it.
Define models using `app.db.Base` and import their modules in `migrations/env.py`
before running `uv run alembic revision --autogenerate -m "Describe the change"`.
