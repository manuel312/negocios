import os
from dotenv import load_dotenv
from google import genai

# Cargar API key
load_dotenv()
cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def cargar_contexto_negocio():
    """Lee el archivo de configuracion del negocio"""
    try:
        with open("negocio.txt", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("Error: no se encontro el archivo negocio.txt")
        return None

def chat_con_gemini(historial):
    """Envia el historial a Gemini y retorna la respuesta"""
    respuesta = cliente.models.generate_content(
        model="gemini-2.5-flash",
        contents=historial
    )
    return respuesta.text

# Cargar contexto del negocio
contexto = cargar_contexto_negocio()
if not contexto:
    exit()

# Historial con el contexto del negocio como primer mensaje
historial = [
    {
        "role": "user",
        "parts": [{"text": f"Vas a actuar con estas instrucciones:\n{contexto}"}]
    },
    {
        "role": "model",
        "parts": [{"text": "Entendido, estoy listo para atender a los clientes."}]
    }
]

print("=== Asistente Virtual de Negocio - Gemini 2.5 ===")
print("Escribe 'salir' para cerrar\n")

while True:
    usuario = input("Cliente: ").strip()

    if usuario.lower() == "salir":
        print("Asistente: Hasta luego, que tenga un buen dia!")
        break

    if usuario == "":
        continue

    historial.append({
        "role": "user",
        "parts": [{"text": usuario}]
    })

    print("Asistente: pensando...")
    respuesta = chat_con_gemini(historial)

    historial.append({
        "role": "model",
        "parts": [{"text": respuesta}]
    })

    print(f"Asistente: {respuesta}\n")