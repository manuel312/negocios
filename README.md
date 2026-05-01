# Asistente Virtual para Negocios - Gemini 2.5

Chatbot de consola configurable para cualquier tipo de negocio.
Solo editando el archivo negocio.txt el bot se adapta automaticamente
al negocio que necesites.

## Funcionalidades
- Responde preguntas sobre el negocio automaticamente
- Memoria de conversacion
- Facil de configurar para cualquier negocio
- Contexto personalizable sin tocar el codigo

## Tecnologias
- Python
- Google GenAI SDK (Gemini 2.5 Flash)

## Instalacion
1. Clonar el repositorio
2. Instalar dependencias:
pip install google-genai python-dotenv

3. Crear archivo .env con tu API key:
GEMINI_API_KEY=tu_api_key_aqui

4. Editar negocio.txt con la informacion de tu negocio

5. Ejecutar:
python chatbot.py

## Casos de uso
- Restaurantes y pizzerias
- Tiendas y negocios locales
- Consultorios medicos
- Cualquier negocio que necesite atencion automatica