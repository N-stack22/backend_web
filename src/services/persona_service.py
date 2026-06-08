from fastapi import HTTPException, status

from src.repository.persona_repository import PersonaRepository
from src.schemas.persona import PersonaCreate, PersonaUpdate


class PersonaService:
    def __init__(self, repository: PersonaRepository | None = None):
        self._repository = repository or PersonaRepository()

    def listar(self) -> list[dict]:
        return self._repository.find_all()

    def obtener(self, doc_identidad: str) -> dict:
        persona = self._repository.find_by_doc(doc_identidad)
        if not persona:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Persona con docIdentidad '{doc_identidad}' no encontrada",
            )
        return persona

    def crear(self, data: PersonaCreate) -> dict:
        if self._repository.find_by_doc(data.doc_identidad):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Ya existe una persona con docIdentidad '{data.doc_identidad}'",
            )
        return self._repository.create(
            data.doc_identidad, data.nombre, data.edad, str(data.correo)
        )

    def actualizar(self, doc_identidad: str, data: PersonaUpdate) -> dict:
        if data.nombre is None and data.edad is None and data.correo is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Debe enviar al menos un campo para actualizar",
            )

        updated = self._repository.update(
            doc_identidad,
            data.nombre,
            data.edad,
            str(data.correo) if data.correo is not None else None,
        )
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Persona con docIdentidad '{doc_identidad}' no encontrada",
            )
        return updated

    def eliminar(self, doc_identidad: str) -> None:
        if not self._repository.delete(doc_identidad):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Persona con docIdentidad '{doc_identidad}' no encontrada",
            )
