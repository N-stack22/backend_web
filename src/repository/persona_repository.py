from src.services.database import get_firestore

COLLECTION = "personas"


class PersonaRepository:
    def _find_doc_ref_by_doc_identidad(self, db, doc_identidad: str):
        docs = (
            db.collection(COLLECTION)
            .where("docIdentidad", "==", doc_identidad)
            .limit(1)
            .stream()
        )
        for doc in docs:
            return doc.reference
        return None

    def find_all(self) -> list[dict]:
        db = get_firestore()
        docs = db.collection(COLLECTION).stream()
        personas = [doc.to_dict() for doc in docs]
        return sorted(personas, key=lambda p: p.get("nombre", ""))

    def find_by_doc(self, doc_identidad: str) -> dict | None:
        db = get_firestore()
        doc_ref = self._find_doc_ref_by_doc_identidad(db, doc_identidad)
        if doc_ref is None:
            return None
        return doc_ref.get().to_dict()

    def create(self, doc_identidad: str, nombre: str, edad: int, correo: str) -> dict:
        db = get_firestore()
        data = {
            "docIdentidad": doc_identidad,
            "nombre": nombre,
            "edad": edad,
            "correo": correo,
        }
        db.collection(COLLECTION).add(data)
        return data

    def update(
        self,
        doc_identidad: str,
        nombre: str | None,
        edad: int | None,
        correo: str | None,
    ) -> dict | None:
        db = get_firestore()
        doc_ref = self._find_doc_ref_by_doc_identidad(db, doc_identidad)
        if doc_ref is None:
            return None

        updates: dict = {}
        if nombre is not None:
            updates["nombre"] = nombre
        if edad is not None:
            updates["edad"] = edad
        if correo is not None:
            updates["correo"] = correo

        doc_ref.update(updates)
        return doc_ref.get().to_dict()

    def delete(self, doc_identidad: str) -> bool:
        db = get_firestore()
        doc_ref = self._find_doc_ref_by_doc_identidad(db, doc_identidad)
        if doc_ref is None:
            return False
        doc_ref.delete()
        return True
