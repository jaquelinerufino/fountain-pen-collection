# Fountain Pen Collection

Interface administrativa para o PostgreSQL da coleção de tintas, com migrations via Alembic.

## Executar

Crie o `.env` a partir do exemplo e ajuste a senha:

```bash
cp .env.example .env
```

```bash
docker compose up --build
```

Abra <http://localhost:8000/admin>. É possível cadastrar, editar, pesquisar e excluir países, marcas, séries, tintas, estoque, penas e canetas. O serviço `migrations` aplica o Alembic antes da interface e reconhece com segurança o schema legado já existente.

## Migrações futuras

Depois de alterar `app/models.py`:

```bash
docker compose run --rm migrations alembic revision --autogenerate -m "descricao"
docker compose run --rm migrations alembic upgrade head
```

Para voltar uma revisão (pode remover dados):

```bash
docker compose run --rm migrations alembic downgrade -1
```
