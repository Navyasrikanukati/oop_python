import time
from concurrent.futures import ThreadPoolExecutor

# Function to call
def func(t:int):
    print(f"Sleeping for {t} seconds.")
    time.sleep(t)


# Using Threadpoolexecutor
time1 = time.perf_counter()

with ThreadPoolExecutor(max_workers=3)as executor:
    # submit tasks just we did with func()
    executor.submit(func, 5)
    executor.submit(func, 4)
    executor.submit(func, 2)

time2 = time.perf_counter()

total = time2 - time1
print(f"Thread Executor Done in {total} seconds.")
