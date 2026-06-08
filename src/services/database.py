import json
import os

import firebase_admin
from firebase_admin import credentials, firestore

_db = None


def _load_credentials():
    cred_json = os.getenv("FIREBASE_CREDENTIALS_JSON")
    if cred_json:
        return credentials.Certificate(json.loads(cred_json))

    cred_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "serviceAccountKey.json")
    if os.path.exists(cred_path):
        return credentials.Certificate(cred_path)

    raise FileNotFoundError(
        "No se encontraron credenciales de Firebase. "
        "En local: coloca serviceAccountKey.json en Practica/Backend/. "
        "En Render: configura la variable FIREBASE_CREDENTIALS_JSON con el JSON completo."
    )


def get_firestore():
    global _db

    if _db is not None:
        return _db

    if not firebase_admin._apps:
        firebase_admin.initialize_app(_load_credentials())

    _db = firestore.client()
    return _db


def init_database() -> None:
    get_firestore()
