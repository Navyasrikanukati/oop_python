import time

def func(t:int):
    print(f"Sleeping for {t} seconds.")
    time.sleep(t)

time1 = time.perf_counter()
func(5)
func(4)
func(2)
time2 = time.perf_counter()

total_time_taken = time2 - time1
print(f"Totak time taken {total_time_taken} seconds.")