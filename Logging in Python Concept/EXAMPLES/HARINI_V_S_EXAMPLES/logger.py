import logging #import python's built-in logging module

logging.basicConfig(level=logging.DEBUG)

logger = logging.getLogger("StudentApp")

logger.info("Application started")

logger.error("Student not found")
