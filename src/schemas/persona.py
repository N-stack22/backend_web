from pydantic import BaseModel, EmailStr, Field


class PersonaBase(BaseModel):
    doc_identidad: str = Field(..., alias="docIdentidad", min_length=1, max_length=20)
    nombre: str = Field(..., min_length=1, max_length=100)
    edad: int = Field(..., ge=0, le=150)
    correo: EmailStr

    model_config = {"populate_by_name": True}


class PersonaCreate(PersonaBase):
    pass


class PersonaUpdate(BaseModel):
    nombre: str | None = Field(None, min_length=1, max_length=100)
    edad: int | None = Field(None, ge=0, le=150)
    correo: EmailStr | None = None


class PersonaResponse(PersonaBase):
    pass
