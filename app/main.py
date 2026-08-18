from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from sqladmin import Admin

from app.admin import CanetaAdmin, EstoqueTintaAdmin, MarcaAdmin, PaisAdmin, PenaAdmin, SerieAdmin, TintaAdmin
from app.database import engine

app = FastAPI(title="Coleção de Tintas", docs_url=None, redoc_url=None)
admin = Admin(app, engine, title="Coleção de Tintas")
for view in (TintaAdmin, EstoqueTintaAdmin, CanetaAdmin, PenaAdmin, MarcaAdmin, SerieAdmin, PaisAdmin):
    admin.add_view(view)


@app.get("/", include_in_schema=False)
def index() -> RedirectResponse:
    return RedirectResponse(url="/admin")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
