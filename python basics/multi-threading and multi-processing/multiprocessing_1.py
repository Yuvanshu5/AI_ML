## Processes that run in parallel
## CPU-bound tasks that are heavy on cpu usage



import multiprocessing
import time


def square_numbers():
    for i in range(1, 6):
        print(f"Square: {i * i}")
        time.sleep(1)


def cube_numbers():
    for i in range(1, 6):
        print(f"Cube: {i * i * i}")
        time.sleep(1)


if __name__ == "__main__":        


    ## create 2 processes
    p1 = multiprocessing.Process(target=square_numbers)     
    p2 = multiprocessing.Process(target=cube_numbers) 
    t = time.time()

    ## start the processes
    p1.start()
    p2.start()

    ## join the processes to wait for their completion
    p1.join()
    p2.join()

    finished = time.time() - t
    print(finished)