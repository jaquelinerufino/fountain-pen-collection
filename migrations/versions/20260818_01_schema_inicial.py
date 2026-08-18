"""Schema inicial da colecao."""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "20260818_01"
down_revision: Union[str, Sequence[str], None] = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table("paises", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("nome", sa.String(100), nullable=False), sa.UniqueConstraint("nome", name="paises_nome_key"))
    op.create_table("penas", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("codigo", sa.String(20), nullable=False), sa.Column("ordem", sa.Integer(), nullable=False), sa.UniqueConstraint("codigo", name="penas_codigo_key"))
    op.create_table("marcas", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("nome", sa.String(150), nullable=False), sa.Column("pais_id", sa.Integer(), sa.ForeignKey("paises.id")), sa.UniqueConstraint("nome", name="marcas_nome_key"))
    op.create_table("series", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("marca_id", sa.Integer(), sa.ForeignKey("marcas.id"), nullable=False), sa.Column("nome", sa.String(150), nullable=False), sa.UniqueConstraint("marca_id", "nome", name="series_marca_id_nome_key"))
    op.create_table(
        "tintas", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("marca_id", sa.Integer(), sa.ForeignKey("marcas.id"), nullable=False),
        sa.Column("serie_id", sa.Integer(), sa.ForeignKey("series.id")),
        sa.Column("nome", sa.String(200), nullable=False), sa.Column("cor", sa.String(50), nullable=False),
        sa.Column("tom", sa.String(250)), sa.Column("shading", sa.String(100)), sa.Column("sheen", sa.String(150)),
        sa.Column("shimmer", sa.String(150)), sa.Column("fluxo", sa.String(100)), sa.Column("secagem", sa.String(100)),
        sa.Column("resistencia_agua", sa.String(100)), sa.Column("pena_recomendada", sa.String(150)),
        sa.UniqueConstraint("marca_id", "nome", name="tintas_marca_id_nome_key"),
    )
    op.create_table(
        "canetas", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("marca_id", sa.Integer(), sa.ForeignKey("marcas.id"), nullable=False),
        sa.Column("modelo", sa.String(150), nullable=False), sa.Column("variante", sa.String(150)),
        sa.Column("pena_id", sa.Integer(), sa.ForeignKey("penas.id")), sa.Column("fluxo", sa.String(30)),
    )
    op.create_table(
        "estoque_tintas", sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("tinta_id", sa.Integer(), sa.ForeignKey("tintas.id", ondelete="CASCADE"), nullable=False),
        sa.Column("tipo", sa.String(50), nullable=False), sa.Column("volume_ml", sa.Numeric(6, 2)),
        sa.Column("quantidade", sa.Integer(), nullable=False, server_default="1"), sa.Column("observacao", sa.Text()),
    )
    op.create_table(
        "tinta_pena_recomendada",
        sa.Column("tinta_id", sa.Integer(), sa.ForeignKey("tintas.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("pena_id", sa.Integer(), sa.ForeignKey("penas.id"), primary_key=True),
    )


def downgrade() -> None:
    for table in ("tinta_pena_recomendada", "estoque_tintas", "canetas", "tintas", "series", "marcas", "penas", "paises"):
        op.drop_table(table)
