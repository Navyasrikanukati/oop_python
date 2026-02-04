import time
from concurrent.futures import ProcessPoolExecutor

# Function to execute
def compute(n:int):   # 5
    print(f"Computing sum of squares up to {n}")  # 1 + 4 + 9 + 16 = 30
    total = sum(i**2 for i in range(1, n))
    return total


# Using ProcessPoolExecutor
if __name__ == "__main__":     # Python Idiom
    time1 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=3) as executor:
        f1 = executor.submit(compute, 10000000)
        f2 = executor.submit(compute, 12000000)
        f3 = executor.submit(compute, 800000)


        # collect Results
        print("Result 1: ", f1.result())
        print("Result 2: ", f2.result())
        print("Result 3: ", f3.result())
    time2 = time.perf_counter()

    print(f"Total time taken {time2 - time1:.2f} seconds.")
