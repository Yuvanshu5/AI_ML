###     Multiprocessing with Process Pool Executor     ###
## Useful for managing a pool of worker processes

from concurrent.futures import ProcessPoolExecutor
import time

def compute_square(number):
    print(f"Square: {number * number}")
    time.sleep(1)

numbers = [1, 2, 3, 4, 5,6,7,8,9,10]

if __name__ == "__main__":

    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(compute_square, numbers)

    for result in results:
        print(result)