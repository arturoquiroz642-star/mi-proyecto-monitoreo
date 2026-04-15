#!/usr/bin/env python3
"""Punto de entrada principal del sistema de monitoreo."""
import os
from app.monitor import WebMonitor
from app.utils import setup_logging, load_config

def main():
    """Ejecuta el monitoreo continuo."""
    setup_logging()
    config = load_config()
    url = os.getenv('MONITOR_URL', config.get('MONITOR_URL', 'https://tu-app.vercel.app'))
    interval = int(os.getenv('CHECK_INTERVAL', config.get('CHECK_INTERVAL', 5)))
    
    monitor = WebMonitor(url, check_interval_minutes=interval)
    monitor.start_monitoring()

if __name__ == "__main__":
    main()