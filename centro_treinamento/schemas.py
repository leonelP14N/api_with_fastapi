from pydantic import Field
from typing import Annotated
from workout_api.contrib.schemas import BaseSchema

class CentroTreinamento(BaseSchema):
    nome: Annotated[str, Field(description="Nome do centro de treinamento", examples="Academia XYZ", max_length=50)]
    endereco: Annotated[str, Field(description="Endereço do centro de treinamento", examples="Rua A, 123", max_length=60)]
    proprietario: Annotated[str, Field(description="Proprietário do centro de treinamento", example='Marcos', max_length=30)]
