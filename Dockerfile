# Usar una imagen base de Python
FROM python:3.11-slim

# Establecer el directorio de trabajo
WORKDIR /app

# Copiar archivos de dependencias
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY bot.py .

# Exponer el puerto
EXPOSE 8000

# Variables de entorno por defecto (pueden ser sobrescritas)
ENV API_URL=http://localhost:3000/api/sendText
ENV API_KEY=81a825e27a72433896d81ca1ee9d3d4c
ENV SESSION_NAME=default
ENV WEBHOOK_URL=/webhook
ENV PORT=8000

# Comando para ejecutar la aplicación
CMD ["python", "bot.py"]
