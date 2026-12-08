# TODO: class Matkul(Base) untuk tabel matkul: id, kode, nama, sks
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base

class Matkul(Base):
    __tablename__ = "matkul"
    id         : Mapped[int] = mapped_column(primary_key=True)
    kode       : Mapped[str] = mapped_column(String(12), unique=True)
    nama       : Mapped[str]
    sks        : Mapped[int]
    semester   : Mapped[int | None] = mapped_column(Integer, nullable=True)
    deskripsi  : Mapped[str | None] = mapped_column(nullable=True)
    