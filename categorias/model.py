from workout_api.contrib.models import BaseModel
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Float

class CategoriaModel(BaseModel):
    __tablename__ = "categorias"
    pk_id: Mapped[int] = mapped_column(primary_key=True)

    nome: Mapped[str] = mapped_column(String[50], unique=True, nullable=False)
    atletas: Mapped['AtletaModel'] = relationship(back_populates="categoria")