from fastapi import FastAPI

app = FastAPI(title="Demo Service")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def root():
    return {"message": "Hello from Kubernetes"}