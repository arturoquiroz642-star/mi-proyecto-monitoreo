"""Funciones auxiliares: logging, configuración, validaciones."""
import logging
import os
from dotenv import load_dotenv

def setup_logging(level=logging.INFO):
    """Configura el sistema de logging."""
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )

def load_config():
    """Carga variables de entorno desde .env y retorna un diccionario."""
    load_dotenv()
    return {
        'GMAIL_USER': os.getenv('GMAIL_USER'),
        'GMAIL_PASSWORD': os.getenv('GMAIL_PASSWORD'),
        'NOTIFICATION_EMAIL': os.getenv('NOTIFICATION_EMAIL'),
        'MONITOR_URL': os.getenv('MONITOR_URL'),
        'CHECK_INTERVAL': os.getenv('CHECK_INTERVAL', '5')
    }

def validate_email_config(config):
    """Verifica que la configuración de correo sea completa."""
    required = ['GMAIL_USER', 'GMAIL_PASSWORD', 'NOTIFICATION_EMAIL']
    return all(config.get(key) for key in required)