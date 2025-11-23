# 📖 Guía de Uso del Bot de WhatsApp

## Inicio Rápido

### Opción 1: Script de inicio automático (Linux/Mac)

```bash
chmod +x start.sh
./start.sh
```

### Opción 2: Docker Compose (Recomendado)

```bash
# Iniciar el bot y el servicio de WhatsApp API
docker-compose up -d

# Ver logs
docker-compose logs -f

# Detener
docker-compose down
```

### Opción 3: Manual

```bash
# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt

# Configurar .env
cp .env.example .env
# Editar .env con tus credenciales

# Ejecutar
python bot.py
```

## Configuración del Servicio de WhatsApp

### Usando WAHA (WhatsApp HTTP API)

1. **Inicia el servicio de WAHA:**
   ```bash
   docker-compose up -d whatsapp-api
   ```

2. **Accede a la interfaz web:**
   - Abre http://localhost:3000/dashboard
   - API Key: El valor de tu `.env`

3. **Conecta WhatsApp:**
   - Ve a "Sessions" → "Add Session"
   - Nombre: `default` (o el que configuraste en `SESSION_NAME`)
   - Escanea el código QR con WhatsApp

4. **Configura el Webhook:**
   - En WAHA, ve a Settings → Webhooks
   - URL: `http://whatsapp-bot:8000/webhook`
   - Events: Marca "message"

## Probando el Bot

### 1. Verificar que está funcionando

```bash
curl http://localhost:8000/
```

Deberías ver:
```json
{
  "status": "online",
  "message": "WhatsApp Bot con FastAPI está funcionando",
  "version": "1.0.0"
}
```

### 2. Enviar un mensaje de prueba

```bash
curl -X POST http://localhost:8000/send \
  -H "Content-Type: application/json" \
  -d '{
    "session": "default",
    "chatId": "5491234567890@c.us",
    "text": "Hola, este es un mensaje de prueba"
  }'
```

**Nota:** Reemplaza `5491234567890` con un número real (incluyendo código de país, sin +)

### 3. Probar comandos desde WhatsApp

Envía estos mensajes desde WhatsApp al número conectado:

- `/start` - Mensaje de bienvenida
- `/help` - Lista de comandos
- `/ping` - Verifica que el bot responda
- `Hola` - Respuesta de saludo
- `Gracias` - Respuesta de agradecimiento

## Estructura de mensajes según la API

### WAHA (WhatsApp HTTP API)

El webhook de WAHA envía mensajes en este formato:

```json
{
  "event": "message",
  "session": "default",
  "payload": {
    "id": "true_1234567890@c.us_3EB...",
    "timestamp": 1234567890,
    "from": "5491234567890@c.us",
    "fromMe": false,
    "body": "Hola",
    "hasMedia": false
  }
}
```

### Ajustar para otras APIs

Si usas otra API de WhatsApp, ajusta la función `webhook()` en `bot.py`:

```python
# Ejemplo para otra estructura
message_id = msg.get("tu_campo_id")
chat_id = msg.get("tu_campo_chat")
message_text = msg.get("tu_campo_texto")
```

## Personalización

### Agregar un nuevo comando

Edita `bot.py` en la función `process_command()`:

```python
elif command == "cotizacion":
    # Aquí podrías hacer una llamada a una API de cotizaciones
    return "💱 Cotización del dólar: $1000 ARS"
```

### Agregar respuestas inteligentes

Edita `bot.py` en la función `process_message()`:

```python
elif "precio" in message_lower:
    return "Para ver precios, usa el comando /cotizacion"
```

### Integrar con APIs externas

Ejemplo de integración con API de clima:

```python
import requests

def get_weather(city):
    api_key = "tu_api_key"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(url)
    data = response.json()
    # Procesar y devolver resultado
    return f"Clima en {city}: {data['weather'][0]['description']}"

# Agregar en process_command()
elif command.startswith("clima"):
    city = command.replace("clima", "").strip()
    return get_weather(city)
```

## Monitoreo

### Ver estadísticas

```bash
curl http://localhost:8000/stats
```

### Ver logs en tiempo real

```bash
# Con Docker Compose
docker-compose logs -f whatsapp-bot

# Sin Docker
# Los logs aparecen en la consola donde ejecutaste bot.py
```

## Deployment en Producción

### 1. Usar un servidor público

Opciones:
- VPS (DigitalOcean, Linode, AWS EC2)
- Heroku
- Railway.app
- Render.com

### 2. Usar HTTPS

```bash
# Instalar certbot
sudo apt install certbot

# Obtener certificado
sudo certbot certonly --standalone -d tudominio.com
```

### 3. Usar un reverse proxy (Nginx)

```nginx
server {
    listen 80;
    server_name tudominio.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 4. Usar process manager (PM2 o systemd)

Con systemd:

```ini
# /etc/systemd/system/whatsapp-bot.service
[Unit]
Description=WhatsApp Bot
After=network.target

[Service]
Type=simple
User=tu-usuario
WorkingDirectory=/ruta/a/Divisas
Environment="PATH=/ruta/a/Divisas/venv/bin"
ExecStart=/ruta/a/Divisas/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Activar:
```bash
sudo systemctl enable whatsapp-bot
sudo systemctl start whatsapp-bot
```

## Solución de Problemas Comunes

### El bot no recibe mensajes

1. Verifica que el webhook esté configurado en WAHA
2. Comprueba que el bot sea accesible desde WAHA
3. Revisa los logs: `docker-compose logs -f whatsapp-bot`

### Error al enviar mensajes

1. Verifica que WhatsApp esté conectado en WAHA
2. Comprueba el `API_KEY` en `.env`
3. Verifica el formato del `chatId` (debe incluir `@c.us`)

### El bot responde varias veces

1. Verifica que no tengas múltiples instancias corriendo
2. Comprueba que el sistema anti-duplicados esté funcionando
3. Revisa los logs para ver si hay mensajes duplicados

### WhatsApp se desconecta

1. Asegúrate de mantener el teléfono conectado a internet
2. No cierres WhatsApp en el teléfono principal
3. Considera usar WhatsApp Business API para producción

## Recursos Adicionales

- [Documentación de FastAPI](https://fastapi.tiangolo.com/)
- [WAHA Documentation](https://waha.devlike.pro/)
- [WhatsApp Business API](https://developers.facebook.com/docs/whatsapp)

## Soporte

Si tienes problemas:

1. Revisa los logs
2. Verifica la configuración en `.env`
3. Consulta la documentación de WAHA
4. Abre un issue en GitHub

---

¡Feliz automatización! 🤖✨
