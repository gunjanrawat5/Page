# Paper

Start a local PostgreSQL server and run these commands from the project root.
The local PostgreSQL role must have permission to create the database.

```sh
createdb -h localhost paper
export DATABASE_URL='postgresql+psycopg://localhost/paper'
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Visit http://127.0.0.1:8000/docs for API docs and
http://127.0.0.1:8000/health for the health endpoint.

`DATABASE_URL` is required by Alembic and the async database session.
The example uses your operating system username as the PostgreSQL role.
For a different role, set `DATABASE_URL` to a URL such as
`postgresql+psycopg://user:password@localhost:5432/paper`.

Define models using `app.db.base.Base` and import their modules in `migrations/env.py`
before running Alembic.

```sh
export DATABASE_URL='postgresql+psycopg://user:password@localhost:5432/paper'
```

Define models using `app.db.Base` and import their modules in `migrations/env.py`
before running `uv run alembic revision --autogenerate -m "Describe the change"`.
