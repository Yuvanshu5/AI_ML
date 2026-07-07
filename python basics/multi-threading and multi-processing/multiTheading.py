##  MULTITHREADING IN PYTHON  ##

## ------------When to use Multithreading?------------ ##
# 1. When you have I/O-bound tasks (e.g., file operations, network requests).
# 2. When you want to improve the responsiveness of applications (e.g., GUI applications).
# 3. When tasks can be performed concurrently without heavy CPU usage.

## ------------When NOT to use Multithreading?------------ ##
# 1. When you have CPU-bound tasks (e.g., heavy computations).
# 2. When tasks require a lot of synchronization, leading to complexity and potential deadlocks.
# 3. When you need true parallelism for CPU-bound tasks (consider multiprocessing instead).

import threading
import time

def print_numbers():
    for i in range(1, 6):
        print(f"Number: {i}")
        time.sleep(1)


def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {letter}")
        time.sleep(1)

# Create threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)


t = time.time()

## start the threads
t1.start()
t2.start()

### Wait for both threads to complete
t1.join()   
t2.join()

finish = time.time()-t
print(finish)
