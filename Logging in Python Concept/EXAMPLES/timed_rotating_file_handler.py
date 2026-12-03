import logging
from logging.handlers import TimedRotatingFileHandler

logger = logging.getLogger("StudentApp")
logger.setLevel(logging.INFO)

handler = TimedRotatingFileHandler(
    "app.log",
    when="midnight", #rotate at midnight
    interval=1, #rotates every 1 day
    backupCount=7 #retains upto seven backup files
)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(filename)s - %(message)s"
)

handler.setFormatter(formatter)

logger.addHandler(handler)

logger.info("Student registered successfully")
logger.info("This was completed successfully")