# 🤖 Bot de WhatsApp con FastAPI

Bot de WhatsApp desarrollado con FastAPI que puede recibir y responder mensajes automáticamente.

## 📋 Características

- ✅ Recibe mensajes mediante webhooks
- ✅ Responde automáticamente con comandos personalizados
- ✅ Evita procesamiento de mensajes duplicados
- ✅ API REST para envío manual de mensajes
- ✅ Sistema de comandos extensible
- ✅ Respuestas inteligentes a mensajes comunes
- ✅ Health checks y estadísticas

## 🚀 Instalación

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Servicio de WhatsApp API (por ejemplo: WAHA - WhatsApp HTTP API)

### Paso 1: Clonar el repositorio

```bash
git clone <tu-repositorio>
cd Divisas
```

### Paso 2: Crear entorno virtual

```bash
python -m venv venv

# En Linux/Mac
source venv/bin/activate

# En Windows
venv\Scripts\activate
```

### Paso 3: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Configurar variables de entorno

Copia el archivo `.env.example` a `.env` y ajusta los valores:

```bash
cp .env.example .env
```

Edita el archivo `.env`:

```env
API_URL=http://localhost:3000/api/sendText
API_KEY=tu_api_key_aqui
SESSION_NAME=default
WEBHOOK_URL=/webhook
PORT=8000
```

### Paso 5: Ejecutar el bot

```bash
python bot.py
```

O usando uvicorn directamente:

```bash
uvicorn bot:app --host 0.0.0.0 --port 8000 --reload
```

## 🐳 Usar con Docker

### Construir la imagen

```bash
docker build -t whatsapp-bot .
```

### Ejecutar el contenedor

```bash
docker run -d -p 8000:8000 --env-file .env --name whatsapp-bot whatsapp-bot
```

## 📖 Uso

### Configurar el Webhook

Una vez que el bot esté corriendo, configura el webhook en tu servicio de WhatsApp API para que apunte a:

```
http://tu-servidor:8000/webhook
```

Si estás probando localmente, puedes usar [ngrok](https://ngrok.com/) para exponer tu servidor:

```bash
ngrok http 8000
```

Luego usa la URL de ngrok como webhook.

### Comandos Disponibles

Los usuarios pueden usar estos comandos en WhatsApp:

- `/start` o `/hola` - Inicia el bot y muestra bienvenida
- `/help` o `/ayuda` - Muestra la lista de comandos
- `/info` - Información sobre el bot
- `/ping` - Verifica que el bot esté activo
- `/divisas` - Ejemplo de comando personalizado

### Endpoints de la API

#### GET `/`
Verifica que el bot está funcionando

```bash
curl http://localhost:8000/
```

#### GET `/health`
Health check

```bash
curl http://localhost:8000/health
```

#### POST `/webhook`
Recibe mensajes entrantes de WhatsApp (configurado automáticamente)

#### POST `/send`
Envía un mensaje manualmente

```bash
curl -X POST http://localhost:8000/send \
  -H "Content-Type: application/json" \
  -d '{
    "session": "default",
    "chatId": "1234567890@c.us",
    "text": "Hola desde la API"
  }'
```

#### GET `/stats`
Obtiene estadísticas del bot

```bash
curl http://localhost:8000/stats
```

## 🔧 Personalización

### Agregar Nuevos Comandos

Edita la función `process_command()` en `bot.py`:

```python
def process_command(command: str, chat_id: str) -> str:
    command = command.lower().strip()

    if command == "tu_comando":
        return "Respuesta a tu comando"
    # ... más comandos
```

### Personalizar Respuestas

Edita la función `process_message()` en `bot.py` para cambiar cómo el bot responde a mensajes regulares.

### Integrar con Servicios Externos

Puedes agregar funcionalidad para:
- Consultar APIs de clima
- Obtener cotizaciones de divisas
- Integrar con bases de datos
- Enviar notificaciones
- Y mucho más...

## 📁 Estructura del Proyecto

```
Divisas/
├── bot.py              # Archivo principal del bot
├── requirements.txt    # Dependencias de Python
├── .env.example       # Ejemplo de configuración
├── .env               # Tu configuración (no incluir en git)
├── Dockerfile         # Configuración de Docker
└── README.md          # Este archivo
```

## 🐛 Solución de Problemas

### El bot no recibe mensajes

1. Verifica que el webhook esté configurado correctamente
2. Revisa los logs del bot para ver errores
3. Asegúrate de que tu servidor sea accesible públicamente o usa ngrok

### Error al enviar mensajes

1. Verifica que `API_URL` y `API_KEY` sean correctos
2. Asegúrate de que el servicio de WhatsApp API esté corriendo
3. Revisa los logs del servicio de WhatsApp

### El bot procesa mensajes duplicados

El bot tiene un sistema anti-duplicados, pero si persiste:
- Verifica que los `message_id` sean únicos
- Ajusta la lógica en el webhook según la estructura de tu API

## 🔐 Seguridad

- **No subas tu archivo `.env` al repositorio**
- Mantén tu `API_KEY` segura
- Usa HTTPS en producción
- Considera agregar autenticación al webhook

## 📝 Licencia

Este proyecto es de código abierto.

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Si tienes problemas o preguntas, abre un issue en el repositorio.

---

Hecho con ❤️ usando FastAPI
