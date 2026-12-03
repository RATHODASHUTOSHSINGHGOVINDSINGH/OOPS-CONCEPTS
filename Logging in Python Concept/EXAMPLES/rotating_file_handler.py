import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("StudentApp")
logger.setLevel(logging.INFO)


handler = RotatingFileHandler(
    "app.log",
    maxBytes=1024,
    backupCount=3 # upto 3 backup files
)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(filename)s - %(message)s"
)

handler.setFormatter(formatter)

logger.addHandler(handler)

for i in range(1000):
    logger.info("Student registered successfully")
    # logger.error("There is an error")
    # logger.critical("This student is not found")