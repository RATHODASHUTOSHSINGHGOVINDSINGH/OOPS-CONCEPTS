import logging # built-in logging module

logging.basicConfig(level=logging.ERROR)

try:
    result = 10/0

except ZeroDivisionError:
    logging.exception("An error occured")
    #logging.error("An error occured",exc_info=True) #exception information