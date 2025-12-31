from pydantic import BaseModel, Field, PositiveFloat
from typing_extensions import Annotated
from workout_api.contrib.schemas import BaseSchema

class Atleta(BaseSchema):
    nome: Annotated[str, Field(description="Nome do atleta", examples="Joao", max_length=100)]
    cpf: Annotated[str, Field(description="CPF do atleta", examples="123.456.789-00", max_length=14)]
    idade: Annotated[int, Field(description="Idade do atleta", ge=0)]
    peso: Annotated[PositiveFloat, Field(description="Peso do atleta", gt=0)]
    altura: Annotated[PositiveFloat, Field(description="Altura do atleta", gt=0)]
    sexo: Annotated[str, Field(description="Sexo do atleta", examples="M", max_length=1)]