from logger import logging

def add(x, y):
    logging.debug(f"Adding {x} and {y}")
    return x + y

logging.debug("Test log entry from test.py")
result = add(5, 7)
logging.debug(f"Result of addition: {result}")



