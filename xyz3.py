import time
import threading

def func(t:int):
    print(f"Sleeping for {t} seconds.")
    time.sleep(t)

time1 = time.perf_counter()

# Creating Threads
t1 = threading.Thread(target=func, args=(5,))  # Slowest
t2 = threading.Thread(target=func, args=(4,))
t3 = threading.Thread(target=func, args=(2,))

# Start Thread
t1.start()
t2.start()
t3.start()

time2 = time.perf_counter()

total_time_taken = time2 - time1
print(f"Totak time taken {total_time_taken} seconds.")