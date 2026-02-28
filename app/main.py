from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "test-single-service is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
