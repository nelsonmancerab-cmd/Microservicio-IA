from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analizar_solicitud(compania, descripcion):

    prompt = f"""
    Analiza la siguiente solicitud de cliente.

    Empresa:
    {compania}

    Solicitud:
    {descripcion}

    IMPORTANTE:
    Responde SOLO con JSON válido.
    No expliques nada.
    No uses markdown.
    No uses texto adicional.

    Usa EXACTAMENTE este formato:

    {{
        "tipo": "",
        "prioridad": "",
        "proximo_paso": "",
        "justificacion": ""
    }}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    contenido = response.choices[0].message.content

    print("RESPUESTA IA:")
    print(contenido)

    try:

        resultado = json.loads(contenido)

        return resultado

    except Exception as e:

        return {
            "error": "La IA no devolvió JSON válido",
            "detalle": str(e),
            "respuesta_original": contenido
        }