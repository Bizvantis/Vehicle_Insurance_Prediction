import os
from logging.handlers import RotatingFileHandler
import from_root
import logging

LOG_DIR="logs"
LOG_FILE="app.log"

MAX_SIZE = 5*1024*1024
BACKUP_SIZE= 3

log_dir_path = os.path.join(from_root(),LOG_DIR)
os.makedirs(log_dir_path,exist_ok=True)

def configure_log():
    logger = logging.getLogger()
    logger.setLevel("DEBUG")

    formatter = logging.Formatter("[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s")

    file_handler = RotatingFileHandler(log_dir_path,maxBytes=MAX_SIZE,backupCount=BACKUP_SIZE)

    file_handler.setLevel("DEBUG")
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

configure_log()
