from sqlalchemy.orm import DeclarativeMeta, Mapped, mapped_column
from uuid import uuid4
from sqlalchemy import UUID
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

class BaseModel(DeclarativeMeta):
    id: Mapped[str] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        default=lambda: str(uuid4()),
        unique=True,
        nullable=False,
    )