# Cadastro de clientes (CRUD)

Sistema web em **Python + Flask + SQLAlchemy**, com banco SQL (SQLite por padrão; PostgreSQL ou MySQL via `DATABASE_URL`).

## Executar
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # ajuste SECRET_KEY e DATABASE_URL
python run.py                                         # http://127.0.0.1:5000
pytest                                                # roda os testes
```
Produção: `gunicorn run:app` atrás de HTTPS, com `COOKIE_SECURE=1`.
Para MySQL, instale também `pymysql`.

## Estrutura
| Arquivo | Função |
|---|---|
| `config.py` | Configuração e segredos via variáveis de ambiente |
| `app/__init__.py` | Application factory, CSRF e cabeçalhos de segurança |
| `app/models.py` | Modelo `Cliente` com restrições no banco |
| `app/forms.py` | Validação (e-mail, CPF com dígito verificador, telefone, duplicidade) |
| `app/routes.py` | Rotas Criar, Listar (busca + paginação), Editar, Excluir |
| `app/templates/`, `app/static/` | Interface web responsiva |
| `tests/` | Testes automatizados |

## Segurança
- Credenciais fora do código (`.env`); TLS no PostgreSQL com `?sslmode=require`.
- ORM parametrizado (sem SQL injection); proteção CSRF; exclusão só via POST.
- Validação no servidor + restrições `unique`/`not null` no banco.
- Cookies `HttpOnly`/`SameSite`, CSP e cabeçalhos de proteção.

## Evoluir
Trocar `db.create_all()` por **Flask-Migrate**, adicionar login (Flask-Login) e novas entidades como novos módulos em `models/forms/routes`.
