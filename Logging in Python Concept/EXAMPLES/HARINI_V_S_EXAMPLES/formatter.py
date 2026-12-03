import logging # python built-in logging module

logger = logging.getLogger("Application")
logger.setLevel(logging.DEBUG)

#python creates or opens a file named app.log
file_handler = logging.FileHandler("app.log")

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

logger.info("Application started")
logger.error("Something went wrong")
logger.critical("This is a very important problem")


