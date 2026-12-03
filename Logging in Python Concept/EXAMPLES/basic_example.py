import logging #import python's built-in logging module

#basicConfig() - Configures the basic logging settings
#level-logging.DEBUG - sets the minimum severity to be recorded
logging.basicConfig(level=logging.DEBUG)

# logging.basicConfig(level=logging.INFO, filename="app.log",filemode="w",
#                     format="%(asctime)s - %(levelname)s - %(message)s")

logging.debug("Sample statement") # record detailed debugging information
logging.info("I am Harini") # Records normal application activities
logging.warning("Something went wrong") # indicates a potential problem
logging.error("An error occurred") # indicates that an operation has failed
logging.critical("This is a critical message")#indicates a serious problem that may affect the application
