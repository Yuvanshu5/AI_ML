import logging   # MUST be first after every restart

logging.basicConfig(
    filename='app.log',
    level=logging.DEBUG,
    filemode='w',
    format='%(asctime)s %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logging.info("Test log entry")
