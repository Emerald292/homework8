import logging

logging.basicConfig(level=logging.ERROR)
try:
    res = 5 / 0
except Exception as e:
    logging.error(f"Сталася помилка: {e}")