import time
from queue import queue, results

while True:
    if queue:
        job_id, data = queue.popleft()
        results[job_id] = "running"
        time.sleep(5)
        results[job_id] = "done"