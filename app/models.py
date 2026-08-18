from decimal import Decimal
from typing import Optional

from sqlalchemy import Column, ForeignKey, Integer, Numeric, String, Table, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

tinta_pena_recomendada = Table(
    "tinta_pena_recomendada",
    Base.metadata,
    Column("tinta_id", ForeignKey("tintas.id", ondelete="CASCADE"), primary_key=True),
    Column("pena_id", ForeignKey("penas.id"), primary_key=True),
)


class Pais(Base):
    __tablename__ = "paises"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)
    marcas: Mapped[list["Marca"]] = relationship(back_populates="pais")

    def __str__(self) -> str:
        return self.nome


class Marca(Base):
    __tablename__ = "marcas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(150), unique=True)
    pais_id: Mapped[Optional[int]] = mapped_column(ForeignKey("paises.id"))
    pais: Mapped[Optional[Pais]] = relationship(back_populates="marcas")
    series: Mapped[list["Serie"]] = relationship(back_populates="marca")
    tintas: Mapped[list["Tinta"]] = relationship(back_populates="marca")
    canetas: Mapped[list["Caneta"]] = relationship(back_populates="marca")

    def __str__(self) -> str:
        return self.nome


class Serie(Base):
    __tablename__ = "series"
    __table_args__ = (UniqueConstraint("marca_id", "nome", name="series_marca_id_nome_key"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    marca_id: Mapped[int] = mapped_column(ForeignKey("marcas.id"))
    nome: Mapped[str] = mapped_column(String(150))
    marca: Mapped[Marca] = relationship(back_populates="series")
    tintas: Mapped[list["Tinta"]] = relationship(back_populates="serie")

    def __str__(self) -> str:
        return self.nome


class Tinta(Base):
    __table_args__ = (UniqueConstraint("marca_id", "nome", name="tintas_marca_id_nome_key"),)
    __tablename__ = "tintas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    marca_id: Mapped[int] = mapped_column(ForeignKey("marcas.id"))
    serie_id: Mapped[Optional[int]] = mapped_column(ForeignKey("series.id"))
    nome: Mapped[str] = mapped_column(String(200))
    cor: Mapped[str] = mapped_column(String(50))
    tom: Mapped[Optional[str]] = mapped_column(String(250))
    shading: Mapped[Optional[str]] = mapped_column(String(100))
    sheen: Mapped[Optional[str]] = mapped_column(String(150))
    shimmer: Mapped[Optional[str]] = mapped_column(String(150))
    fluxo: Mapped[Optional[str]] = mapped_column(String(100))
    secagem: Mapped[Optional[str]] = mapped_column(String(100))
    resistencia_agua: Mapped[Optional[str]] = mapped_column(String(100))
    pena_recomendada: Mapped[Optional[str]] = mapped_column(String(150))
    marca: Mapped[Marca] = relationship(back_populates="tintas")
    serie: Mapped[Optional[Serie]] = relationship(back_populates="tintas")
    estoque: Mapped[list["EstoqueTinta"]] = relationship(back_populates="tinta", cascade="all, delete-orphan")
    penas_recomendadas: Mapped[list["Pena"]] = relationship(secondary=tinta_pena_recomendada, back_populates="tintas_recomendadas")

    def __str__(self) -> str:
        return self.nome


class EstoqueTinta(Base):
    __tablename__ = "estoque_tintas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tinta_id: Mapped[int] = mapped_column(ForeignKey("tintas.id", ondelete="CASCADE"))
    tipo: Mapped[str] = mapped_column(String(50))
    volume_ml: Mapped[Optional[Decimal]] = mapped_column(Numeric(6, 2))
    quantidade: Mapped[int] = mapped_column(Integer, default=1, server_default="1")
    observacao: Mapped[Optional[str]] = mapped_column(Text)
    tinta: Mapped[Tinta] = relationship(back_populates="estoque")

    def __str__(self) -> str:
        return f"Item {self.id} ({self.quantidade})"


class Pena(Base):
    __tablename__ = "penas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    codigo: Mapped[str] = mapped_column(String(20), unique=True)
    ordem: Mapped[int] = mapped_column(Integer)
    canetas: Mapped[list["Caneta"]] = relationship(back_populates="pena")
    tintas_recomendadas: Mapped[list[Tinta]] = relationship(secondary=tinta_pena_recomendada, back_populates="penas_recomendadas")

    def __str__(self) -> str:
        return self.codigo


class Caneta(Base):
    __tablename__ = "canetas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    marca_id: Mapped[int] = mapped_column(ForeignKey("marcas.id"))
    modelo: Mapped[str] = mapped_column(String(150))
    variante: Mapped[Optional[str]] = mapped_column(String(150))
    pena_id: Mapped[Optional[int]] = mapped_column(ForeignKey("penas.id"))
    fluxo: Mapped[Optional[str]] = mapped_column(String(30))
    marca: Mapped[Marca] = relationship(back_populates="canetas")
    pena: Mapped[Optional[Pena]] = relationship(back_populates="canetas")

    def __str__(self) -> str:
        return self.modelo
