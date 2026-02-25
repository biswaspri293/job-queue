import uuid
from collections import deque

queue = deque()
results = {}

def add_job(data):
    job_id = str(uuid.uuid4())
    queue.append((job_id, data))
    results[job_id] = "queued"
    return job_id