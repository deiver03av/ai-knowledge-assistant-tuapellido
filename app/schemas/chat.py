<<<<<<< HEAD
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Entrada del endpoint de chat."""

    question: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="Pregunta del usuario (3 a 2000 caracteres).",
=======
from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
    )

    question: str = Field(
        min_length=3,
        max_length=2000,
>>>>>>> profe/main
        examples=["¿Qué es FastAPI?"],
    )


class ChatResponse(BaseModel):
<<<<<<< HEAD
    """Salida del endpoint de chat."""

    answer: str
    provider: str
    
=======
    answer: str
    provider: str
>>>>>>> profe/main
