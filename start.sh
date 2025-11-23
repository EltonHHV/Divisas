#!/bin/bash

echo "🤖 Iniciando Bot de WhatsApp con FastAPI"
echo "========================================="

# Verificar si existe el archivo .env
if [ ! -f .env ]; then
    echo "⚠️  No se encontró el archivo .env"
    echo "Copiando .env.example a .env..."
    cp .env.example .env
    echo "✅ Archivo .env creado"
    echo ""
    echo "⚠️  IMPORTANTE: Edita el archivo .env con tus credenciales antes de continuar"
    echo "Presiona ENTER para continuar o Ctrl+C para salir y editar .env"
    read
fi

# Verificar si existe el entorno virtual
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
    echo "✅ Entorno virtual creado"
fi

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias
echo "📥 Instalando dependencias..."
pip install -r requirements.txt

echo ""
echo "✅ Todo listo!"
echo ""
echo "🚀 Iniciando el bot..."
echo "El bot estará disponible en: http://localhost:8000"
echo "Presiona Ctrl+C para detener el bot"
echo ""

# Ejecutar el bot
python bot.py
