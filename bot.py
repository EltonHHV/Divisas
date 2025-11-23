from fastapi import FastAPI, Request
from pydantic import BaseModel
import requests
import os
from dotenv import load_dotenv
from typing import Optional

# Cargar variables de entorno
load_dotenv()

# Configuración
API_URL = os.getenv("API_URL", "http://localhost:3000/api/sendText")
API_KEY = os.getenv("API_KEY", "81a825e27a72433896d81ca1ee9d3d4c")
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "/webhook")
SESSION_NAME = os.getenv("SESSION_NAME", "default")

app = FastAPI(title="WhatsApp Bot", version="1.0.0")

# Guardar los IDs de los mensajes procesados para evitar duplicados
procesados = set()

# Modelos de datos
class MessageData(BaseModel):
    session: str
    chatId: str
    text: str

# Función para enviar un mensaje de texto a través de la API
def send_text(chat_id: str, text: str) -> bool:
    """
    Envía un mensaje de texto a través de la API de WhatsApp

    Args:
        chat_id: ID del chat (número de teléfono)
        text: Texto del mensaje

    Returns:
        bool: True si el mensaje se envió correctamente, False en caso contrario
    """
    payload = {
        "session": SESSION_NAME,
        "chatId": chat_id,
        "text": text
    }
    headers = {
        "Content-Type": "application/json",
        "x-api-key": API_KEY
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers)
        if response.status_code == 201:
            print(f"✅ Mensaje enviado a {chat_id}")
            return True
        else:
            print(f"❌ Error al enviar mensaje a {chat_id}: {response.status_code}")
            print(f"Respuesta: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Excepción al enviar mensaje: {str(e)}")
        return False


def process_command(command: str, chat_id: str) -> str:
    """
    Procesa comandos del usuario

    Args:
        command: Comando recibido (sin el prefijo /)
        chat_id: ID del chat

    Returns:
        str: Respuesta al comando
    """
    command = command.lower().strip()

    if command == "start" or command == "hola":
        return """¡Hola! 👋 Soy tu bot de WhatsApp.

Comandos disponibles:
/help - Mostrar esta ayuda
/info - Información del bot
/ping - Verificar si el bot está activo
/divisas - Información sobre divisas (ejemplo)

¡Escribe un mensaje y te responderé!"""

    elif command == "help" or command == "ayuda":
        return """📋 *Comandos disponibles:*

/start - Iniciar el bot
/help - Mostrar ayuda
/info - Información del bot
/ping - Verificar conexión
/divisas - Info sobre divisas

Puedes escribir cualquier mensaje y te responderé."""

    elif command == "info":
        return """ℹ️ *Información del Bot*

🤖 Bot de WhatsApp con FastAPI
📦 Versión: 1.0.0
🔧 Powered by Python + FastAPI

Este bot puede procesar mensajes y responder automáticamente."""

    elif command == "ping":
        return "🏓 Pong! El bot está activo y funcionando correctamente."

    elif command == "divisas":
        return """💱 *Información sobre Divisas*

Este es un ejemplo de comando personalizado.
Aquí puedes agregar información sobre:
- Tipos de cambio
- Conversiones de moneda
- Cotizaciones actuales

¡Personaliza este comando según tus necesidades!"""

    else:
        return f"❓ Comando desconocido: /{command}\nEscribe /help para ver los comandos disponibles."


def process_message(message_text: str, chat_id: str) -> str:
    """
    Procesa mensajes regulares (no comandos)

    Args:
        message_text: Texto del mensaje
        chat_id: ID del chat

    Returns:
        str: Respuesta al mensaje
    """
    message_lower = message_text.lower().strip()

    # Saludos
    if any(saludo in message_lower for saludo in ["hola", "buenos dias", "buenas tardes", "buenas noches", "hey", "hi"]):
        return "¡Hola! 👋 ¿Cómo puedo ayudarte hoy? Escribe /help para ver lo que puedo hacer."

    # Despedidas
    elif any(despedida in message_lower for despedida in ["adios", "chau", "hasta luego", "bye", "nos vemos"]):
        return "¡Hasta luego! 👋 Que tengas un excelente día. Escribe cuando necesites ayuda."

    # Agradecimientos
    elif any(gracias in message_lower for gracias in ["gracias", "thank you", "muchas gracias"]):
        return "¡De nada! 😊 Estoy aquí para ayudarte. ¿Necesitas algo más?"

    # Preguntas sobre el bot
    elif any(pregunta in message_lower for pregunta in ["que puedes hacer", "qué puedes hacer", "como funciona", "cómo funciona"]):
        return "Puedo responder a tus mensajes y ejecutar comandos. Escribe /help para ver todos los comandos disponibles."

    # Respuesta genérica
    else:
        return f"📨 Recibí tu mensaje: '{message_text}'\n\n¿Necesitas ayuda? Escribe /help para ver los comandos disponibles."


@app.get("/")
async def root():
    """Endpoint raíz para verificar que el bot está funcionando"""
    return {
        "status": "online",
        "message": "WhatsApp Bot con FastAPI está funcionando",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post(WEBHOOK_URL)
async def webhook(request: Request):
    """
    Webhook para recibir mensajes entrantes de WhatsApp
    """
    try:
        # Obtener datos del webhook
        data = await request.json()
        print(f"📥 Webhook recibido: {data}")

        # Extraer información del mensaje
        # Nota: La estructura puede variar según tu API de WhatsApp
        # Ajusta estos campos según la estructura de tu webhook

        if "messages" in data:
            messages = data["messages"]
        elif "message" in data:
            messages = [data["message"]]
        else:
            messages = [data]

        for msg in messages:
            # Extraer datos del mensaje
            message_id = msg.get("id") or msg.get("messageId") or msg.get("_data", {}).get("id", {}).get("id")
            chat_id = msg.get("from") or msg.get("chatId") or msg.get("author")
            message_text = msg.get("body") or msg.get("text") or msg.get("message")

            # Verificar que tenemos los datos necesarios
            if not message_id or not chat_id or not message_text:
                print(f"⚠️ Mensaje incompleto: {msg}")
                continue

            # Evitar procesar mensajes duplicados
            if message_id in procesados:
                print(f"⏭️ Mensaje ya procesado: {message_id}")
                continue

            # Marcar como procesado
            procesados.add(message_id)

            # Limitar el tamaño del set para evitar que crezca indefinidamente
            if len(procesados) > 1000:
                procesados.clear()

            print(f"💬 Procesando mensaje de {chat_id}: {message_text}")

            # Determinar la respuesta
            response_text = ""

            # Verificar si es un comando (empieza con /)
            if message_text.startswith("/"):
                command = message_text[1:].strip()
                response_text = process_command(command, chat_id)
            else:
                response_text = process_message(message_text, chat_id)

            # Enviar respuesta
            if response_text:
                send_text(chat_id, response_text)

        return {"status": "success", "message": "Webhook procesado correctamente"}

    except Exception as e:
        print(f"❌ Error al procesar webhook: {str(e)}")
        import traceback
        traceback.print_exc()
        return {"status": "error", "message": str(e)}


@app.post("/send")
async def send_message(message: MessageData):
    """
    Endpoint manual para enviar mensajes

    Body:
    {
        "session": "default",
        "chatId": "1234567890@c.us",
        "text": "Mensaje de prueba"
    }
    """
    success = send_text(message.chatId, message.text)
    if success:
        return {"status": "success", "message": "Mensaje enviado correctamente"}
    else:
        return {"status": "error", "message": "Error al enviar mensaje"}


@app.get("/stats")
async def get_stats():
    """Obtener estadísticas del bot"""
    return {
        "mensajes_procesados": len(procesados),
        "bot_status": "online"
    }


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    print(f"🚀 Iniciando bot en puerto {port}...")
    uvicorn.run(app, host="0.0.0.0", port=port)
