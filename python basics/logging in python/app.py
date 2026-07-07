import logging   # MUST be first after every restart

## logging settings
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('app1.log'), 
        logging.StreamHandler()
    ]
)


logger1 = logging.getLogger('ArithmethicApp')

def add(a,b):
    logger1.debug(f"Adding {a} and {b}")
    return a + b    


def subtract(a,b):
    logger1.debug(f"Subtracting {b} from {a}")
    return a - b

def multiply(a,b):
    logger1.debug(f"Multiplying {a} and {b}")
    return a * b

def divide(a,b):
    try:
      logger1.debug(f"Dividing {a} by {b}")
      return a / b
    except ZeroDivisionError:
      logger1.error("Division by zero attempted")
      return None
    



add(5, 3)
subtract(10, 4)
multiply(2, 6)
divide(8, 0)
