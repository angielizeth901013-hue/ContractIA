
import os
import json

from openai import OpenAI
from dotenv import load_dotenv
from instrucciones import PROMPT_EXPERTO

load_dotenv()


def consultar_asistente(
    pregunta,
    paginas_pliego,
    paginas_oferta
):

    clave = os.getenv("OPENAI_API_KEY")

    if not clave:
        return "Falta configurar la clave API."

    if not paginas_pliego or not paginas_oferta:
        return "Debe cargar los documentos del proceso y la oferta."

    documentos = json.dumps(
        {
            "pliego": paginas_pliego,
            "oferta": paginas_oferta
        },
        ensure_ascii=False
    )

    if len(documentos) > 150000:
        return (
            "El expediente supera el limite de "
            "esta version. Debe procesarse por grupos."
        )

    cliente = OpenAI(api_key=clave)

    respuesta = cliente.responses.create(
        model=os.getenv(
            "OPENAI_MODEL",
            "gpt-6.2-astra"
        ),
        instructions=PROMPT_EXPERTO,
        input=(
            "Realiza una revision documental detallada. "
            "Identifica requisitos, evidencias, fechas, "
            "valores, omisiones e inconsistencias. "
            "Cita el archivo y la pagina correspondiente. "
            "No inventes informacion.\n\n"
            "DOCUMENTOS:\n"
            + documentos
            + "\n\nCONSULTA:\n"
            + pregunta
        ),
        store=False
    )

    return respuesta.output_text
