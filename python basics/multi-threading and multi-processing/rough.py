# import threading
# import time

# def task(x):
#     print(f"Thread {x} is running")
#     time.sleep(2)
#     print(f"Thread {x} has finished")

# threads = []

# for i in range(1, 4):
#     t = threading.Thread(target=task, args=(i,))
#     threads.append(t)
#     t.start()

# for t in threads:
#     t.join()

# print("All tasks done")



# import threading

# results = []

# def add(a, b):
#     results.append(a + b)

# t1 = threading.Thread(target=add, args=(2, 3))
# t2 = threading.Thread(target=add, args=(4, 5))

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print(results)




import threading
import requests
import time

def thread_number(number):
    print(f"Thread {number} is running\n")
    time.sleep(2)
    print(f"Thread {number} has finished\n")


thread =[]

for i in range(1, 6):
    t = threading.Thread(target=thread_number, args=(i,))
    thread.append(t)
    t.start()

    
for t in thread:
    t.join()

print("All tasks done")    