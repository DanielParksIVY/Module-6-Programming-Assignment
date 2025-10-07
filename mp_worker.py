import time
import random
from datetime import datetime
import multiprocessing

def worker():
    """Worker function for multiprocessing: sleeps a random 0-1s and prints a timestamp."""
    wait_time = random.random()
    time.sleep(wait_time)
    print(f"Process {multiprocessing.current_process().name} waited {wait_time:.2f}s - Current time: {datetime.now()}")

if __name__ == '__main__':
    # Allow running directly for quick smoke tests
    processes = []
    for i in range(3):
        p = multiprocessing.Process(target=worker, name=f"Worker-{i+1}")
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
