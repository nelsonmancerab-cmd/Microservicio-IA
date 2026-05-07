from fastapi import APIRouter
from app.services.ai_service import analizar_solicitud

router = APIRouter()

@router.post("/procesar")
def procesar(data: dict):

    resultado = analizar_solicitud(
        data["compania"],
        data["solicitud_descripcion"]
    )

    return resultado