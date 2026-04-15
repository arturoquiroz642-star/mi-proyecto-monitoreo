import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time
import schedule
import logging
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WebMonitor:
    def __init__(self, url, check_interval_minutes=5):
        self.url = url
        self.check_interval = check_interval_minutes
        self.is_down = False
        
    def check_website(self):
        """Verifica si el sitio web está funcionando"""
        try:
            response = requests.get(self.url, timeout=10, verify=False)
            if response.status_code == 200:
                if self.is_down:
                    self.send_notification(
                        f"✅ RECUPERADO: {self.url} está funcionando nuevamente",
                        f"El sitio {self.url} ha vuelto a estar operativo.\nCódigo: {response.status_code}"
                    )
                    self.is_down = False
                logger.info(f"✅ {self.url} está OK - {datetime.now()}")
                return True
            else:
                self.handle_error(f"Código de error: {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            self.handle_error(str(e))
            return False
    
    def handle_error(self, error_msg):
        """Maneja los errores y envía notificaciones"""
        logger.error(f"❌ Error en {self.url}: {error_msg}")
        
        if not self.is_down:
            self.is_down = True
            self.send_notification(
                f"🚨 ALERTA: {self.url} está CAÍDO",
                f"El sitio {self.url} no está accesible.\nError: {error_msg}\nHora: {datetime.now()}"
            )
    
    def send_notification(self, subject, body):
        """Envía notificación por correo electrónico"""
        try:
            sender_email = os.getenv('GMAIL_USER')
            sender_password = os.getenv('GMAIL_PASSWORD')
            receiver_email = os.getenv('NOTIFICATION_EMAIL')
            
            if not all([sender_email, sender_password, receiver_email]):
                logger.error("Faltan variables de entorno para el correo")
                return
            
            message = MIMEMultipart()
            message['From'] = sender_email
            message['To'] = receiver_email
            message['Subject'] = subject
            
            message.attach(MIMEText(body, 'plain'))
            
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(sender_email, sender_password)
                server.send_message(message)
            
            logger.info(f"Notificación enviada: {subject}")
        except Exception as e:
            logger.error(f"Error al enviar notificación: {e}")
    
    def start_monitoring(self):
        """Inicia el monitoreo continuo"""
        logger.info(f"Iniciando monitoreo de {self.url} cada {self.check_interval} minutos")
        
        # Ejecutar inmediatamente
        self.check_website()
        
        # Programar verificaciones periódicas
        schedule.every(self.check_interval).minutes.do(self.check_website)
        
        while True:
            schedule.run_pending()
            time.sleep(1)

if __name__ == "__main__":
    url_to_monitor = os.getenv('MONITOR_URL', 'https://tu-app.vercel.app')
    monitor = WebMonitor(url_to_monitor)
    monitor.start_monitoring()