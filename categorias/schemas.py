from pydantic import BaseModel, Field, PositiveFloat
from typing_extensions import Annotated
from workout_api.contrib.schemas import BaseSchema

class Atleta(BaseSchema):
    nome: Annotated[str, Field(description="Nome da categoria", examples="scale", max_length=10)]
