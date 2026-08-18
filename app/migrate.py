"""Inicializa o Alembic sem destruir um schema legado já existente."""
from alembic import command
from alembic.config import Config
from sqlalchemy import inspect

from app.database import engine

MANAGED_TABLES = {"canetas", "estoque_tintas", "marcas", "paises", "penas", "series", "tinta_pena_recomendada", "tintas"}


def main() -> None:
    config = Config("alembic.ini")
    existing = set(inspect(engine).get_table_names())
    if "alembic_version" not in existing:
        managed_existing = existing & MANAGED_TABLES
        if managed_existing == MANAGED_TABLES:
            command.stamp(config, "head")
        elif managed_existing:
            missing = ", ".join(sorted(MANAGED_TABLES - managed_existing))
            raise RuntimeError(f"Schema parcial encontrado. Tabelas ausentes: {missing}")
    command.upgrade(config, "head")


if __name__ == "__main__":
    main()
