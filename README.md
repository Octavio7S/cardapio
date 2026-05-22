# Cardápio

Projeto Django simples para gerenciar menus de restaurantes.

Instalação e execução

1. Crie e ative um ambiente virtual (recomendado):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # se existir
```

2. Aplicar migrações (usa `db.sqlite3` no repositório):

```bash
python3 manage.py migrate
```

3. Rodar o servidor de desenvolvimento:

```bash
python3 manage.py runserver
```

Testes

```bash
python3 manage.py test
```

Observações

- A aplicação expõe a página institucional na raiz do app `menu`.
- Rotas principais: `/` (institucional) e `/<restaurant_slug>/` (home do restaurante).
