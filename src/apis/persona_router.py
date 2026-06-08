from fastapi import APIRouter

from src.schemas.persona import PersonaCreate, PersonaResponse, PersonaUpdate
from src.services.persona_service import PersonaService

router = APIRouter(prefix="/api/personas", tags=["personas"])
service = PersonaService()


@router.get("", response_model=list[PersonaResponse])
def listar_personas():
    return service.listar()


@router.get("/{doc_identidad}", response_model=PersonaResponse)
def obtener_persona(doc_identidad: str):
    return service.obtener(doc_identidad)


@router.post("", response_model=PersonaResponse, status_code=201)
def crear_persona(data: PersonaCreate):
    return service.crear(data)


@router.put("/{doc_identidad}", response_model=PersonaResponse)
def actualizar_persona(doc_identidad: str, data: PersonaUpdate):
    return service.actualizar(doc_identidad, data)


@router.delete("/{doc_identidad}", status_code=204)
def eliminar_persona(doc_identidad: str):
    service.eliminar(doc_identidad)
