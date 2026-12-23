from fastapi import FastAPI
app = FastAPI(title="StudyPlan V2 API", version="0.1.0")
@app.get("/health", tags=["infrastructure"])
def health() -> dict[str, str]:
    return {"status": "ok"}
