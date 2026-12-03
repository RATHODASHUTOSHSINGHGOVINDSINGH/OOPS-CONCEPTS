import logging # python built-in logging module

logger = logging.getLogger("Application")

logger.setLevel(logging.DEBUG)

#StreamHandler() attaches the handler to the logger
console_handler = logging.StreamHandler()

#addHandler() attaches the handler to the logger
logger.addHandler(console_handler)

# info() message will be displayed in the console
logger.info("Application started")