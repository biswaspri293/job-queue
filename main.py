from fastapi import FastAPI
from queue import add_job, results

app = FastAPI()

@app.post("/submit")
def submit(data: str):
    job_id = add_job(data)
    return {"job_id": job_id}

@app.get("/status")
def status(job_id: str):
    return {"status": results.get(job_id)}