# Sistema de Monitoreo Web con CI/CD

## Configuración

1. **Configurar Gmail para notificaciones:**
   - Activar verificación en 2 pasos
   - Generar contraseña de aplicación

2. **Variables de entorno en GitHub:**
   - GMAIL_USER
   - GMAIL_PASSWORD
   - NOTIFICATION_EMAIL
   - MONITOR_URL

3. **Desplegar en Vercel:**
   ```bash
   vercel --prod