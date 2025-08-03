# shared/logger.py
import logging
import os
from datetime import datetime
from logging.handlers import RotatingFileHandler

log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)

# Archivo de log con fecha
log_file = os.path.join(log_dir, f"{datetime.today().date()}.log")

# Configuración básica
logging.basicConfig( 
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        RotatingFileHandler(log_file, maxBytes=50*1024*1024, backupCount=5, encoding='utf-8'),  # 50 MB
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("app_logger")


if __name__ == "__main__":
    logger.info("Logger configurado correctamente")
    logger.warning("Este es un mensaje de advertencia")
    logger.error("Este es un mensaje de error")
    logger.debug("Este es un mensaje de depuración (no se mostrará por el nivel INFO)")
    logger.critical("Este es un mensaje crítico")