import threading
import time
import random

condition = threading.Condition()
cmd = None

def worker(n):
    global cmd
    while True:
        condition.acquire()
        condition.wait()
        cur = cmd
        print(f"Worker {n} got command: {cur}")
        if cur == "shutdown":
            condition.release()
            break
        condition.release()

def dispatcher(workers):
    global cmd
    while True:
        alive = any(w.is_alive() for w in workers)
        if not alive:
            break
        time.sleep(5)
        cmd = random.choice(["load", "process", "shutdown"])
        print(f"Dispatcher set: {cmd}")
        with condition:
            condition.notify()

workers = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i+1,))
    t.start()
    workers.append(t)

dispatcher(workers)

for w in workers:
    w.join()