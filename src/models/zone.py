from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from ..app.database import Base

class Zone(Base):
    __tablename__ = "zones"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True)  # e.g., NORTH, SOUTH, HOUSTON
    name: Mapped[str] = mapped_column(String(128))
