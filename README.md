# Isy.One: cadastro de clientes

Projeto feito em hackathon com a Isy.One. É um painel para cadastrar, editar e filtrar clientes por categoria.

Site: https://projento-vencedor.vercel.app

## Como funciona

- `index.html`: o painel, com filtros, lista de clientes e formulário de cadastro (Tailwind CSS por CDN)
- `app.py`: API em FastAPI com SQLAlchemy e SQLite. Valida os dados com Pydantic e responde em `/api/v1/clientes` e `/api/v1/categorias`

## Como rodar

```
pip install -r requirements.txt
uvicorn app:app --reload
```

A API sobe em http://127.0.0.1:8000 e a documentação fica em http://127.0.0.1:8000/docs. Depois é só abrir o `index.html`.
