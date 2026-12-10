from fastapi import FastAPI

app = FastAPI(title="Paper")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
