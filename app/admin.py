from sqladmin import ModelView

from app.models import Caneta, EstoqueTinta, Marca, Pais, Pena, Serie, Tinta


class PaisAdmin(ModelView, model=Pais):
    name, name_plural, icon = "País", "Países", "fa-solid fa-earth-americas"
    column_list = [Pais.id, Pais.nome]
    column_searchable_list = [Pais.nome]


class MarcaAdmin(ModelView, model=Marca):
    name, name_plural, icon = "Marca", "Marcas", "fa-solid fa-tag"
    column_list = [Marca.id, Marca.nome, Marca.pais]
    column_searchable_list = [Marca.nome]


class SerieAdmin(ModelView, model=Serie):
    name, name_plural, icon = "Série", "Séries", "fa-solid fa-layer-group"
    column_list = [Serie.id, Serie.nome, Serie.marca]
    column_searchable_list = [Serie.nome]


class TintaAdmin(ModelView, model=Tinta):
    name, name_plural, icon = "Tinta", "Tintas", "fa-solid fa-droplet"
    column_list = [Tinta.id, Tinta.nome, Tinta.marca, Tinta.serie, Tinta.cor]
    column_searchable_list = [Tinta.nome, Tinta.cor, Tinta.tom]
    page_size = 50


class EstoqueTintaAdmin(ModelView, model=EstoqueTinta):
    name, name_plural, icon = "Item do estoque", "Estoque", "fa-solid fa-boxes-stacked"
    column_list = [EstoqueTinta.id, EstoqueTinta.tinta, EstoqueTinta.tipo, EstoqueTinta.volume_ml, EstoqueTinta.quantidade]
    column_searchable_list = [EstoqueTinta.tipo, EstoqueTinta.observacao]


class PenaAdmin(ModelView, model=Pena):
    name, name_plural, icon = "Pena", "Penas", "fa-solid fa-pen-nib"
    column_list = [Pena.id, Pena.codigo, Pena.ordem]
    column_searchable_list = [Pena.codigo]


class CanetaAdmin(ModelView, model=Caneta):
    name, name_plural, icon = "Caneta", "Canetas", "fa-solid fa-pen"
    column_list = [Caneta.id, Caneta.marca, Caneta.modelo, Caneta.variante, Caneta.pena, Caneta.fluxo]
    column_searchable_list = [Caneta.modelo, Caneta.variante, Caneta.fluxo]
