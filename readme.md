# FastAPI Background Job Queue

Simple distributed-style background job queue built with FastAPI and Python.

Simulates systems like Celery, Sidekiq, or AWS SQS workers.

---

## Features

* Submit background jobs via API
* Worker processes jobs asynchronously
* Check job status
* Unique job IDs
* Queue-based architecture

---

## Tech Stack

* Python
* FastAPI
* Uvicorn
* UUID
* Queue-based processing

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/job-queue.git
cd job-queue

pip install fastapi uvicorn
```

---

## Run API

```bash
uvicorn main:app --reload
```

---

## Run Worker (separate terminal)

```bash
python worker.py
```

---

## API Endpoints

### Submit Job

```
POST /submit
```

Returns:

```
{
  "job_id": "uuid"
}
```

---

### Check Job Status

```
GET /status?job_id=uui
```
