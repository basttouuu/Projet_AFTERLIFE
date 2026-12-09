# L'Afterlife — gestion des commandes du bar

Projet Yboost B2 Dev : une API, une interface client et un dashboard du personnel pour prendre et suivre les
commandes du bar L'Afterlife.

## Architecture

```
navigateur ──HTTPS──▶ web (React + TypeScript, servi par Nginx)
     │
     └────JSON / HTTPS──▶ api (Python + FastAPI) ──SQL──▶ PostgreSQL
```

L'interface ne parle qu'à l'API ; seule l'API accède à la base.

| Dossier | Contenu |
|---|---|
| `api/` | API FastAPI : `app/main.py` (point d'entrée), `app/core/config.py` (variables d'environnement), `app/db.py` (connexion SQLAlchemy), `app/routers/` (routes), `tests/` (Pytest) |
| `web/` | Interface React + TypeScript (Vite) : `src/api/client.ts` est le seul endroit qui appelle l'API |
| `docker-compose.yml` | Lance la base, l'API et l'interface |

## Lancer le projet en local (Docker)

Prérequis : Docker Desktop.

```bash
cp .env.example .env      # puis changer le mot de passe de la base
docker compose up --build
```

| Service | URL |
|---|---|
| Interface | http://localhost:8080 |
| API | http://localhost:8000 |
| Documentation de l'API (OpenAPI) | http://localhost:8000/docs |

Les données de la base sont gardées dans le volume `db-data`. `docker compose down -v` les efface.

## Développer sans Docker

**API** (Python 3.12) :

```bash
cd api
python -m venv .venv
.venv/Scripts/activate            # Windows ; sous macOS/Linux : source .venv/bin/activate
pip install -r requirements-dev.txt
# DATABASE_URL doit pointer vers une base PostgreSQL (voir .env.example)
uvicorn app.main:app --reload
pytest                            # tests
ruff check . && ruff format --check .   # lint
```

**Interface** (Node 22) :

```bash
cd web
npm install
npm run dev          # http://localhost:5173
npm run lint         # ESLint
npm run typecheck    # tsc --noEmit
npm run build
```

## Variables d'environnement

Toutes les variables attendues sont listées dans [`.env.example`](.env.example). Le fichier `.env` n'est jamais
commité.

| Variable | Utilisée par | Rôle |
|---|---|---|
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | base (Docker) | Identifiants de la base locale |
| `DATABASE_URL` | API | URL de la base ; une URL `postgres://` (Scalingo) est convertie automatiquement |
| `CORS_ORIGINS` | API | Domaines autorisés à appeler l'API, séparés par des virgules |
| `VITE_API_URL` | interface | URL de l'API, figée au moment du build |

## Routes

### Routes qui traitent les données (API)

| Méthode | Route | Accès | Rôle |
|---|---|---|---|
| GET | `/health` | Public | État de l'API et de la connexion à la base (200, ou 503 si la base est injoignable) |

### Routes qui distribuent des vues (interface)

| Route | Vue |
|---|---|
| `/` | Page d'accueil (affiche pour l'instant l'état de l'API) |

## Choix techniques

| Choix | Pourquoi |
|---|---|
| PostgreSQL | Conseillé par le sujet, addon disponible sur Scalingo |
| SQLAlchemy 2 + psycopg 3 | ORM standard avec FastAPI, pilote PostgreSQL maintenu |
| Vite | Outil de build React recommandé, build statique servi par Nginx |
| ESLint + typescript-eslint | Demandé par le sujet (FT-9) ; TypeScript reste en 6.0 tant que typescript-eslint ne supporte pas la 7 |
| Ruff | Lint et formatage Python en un seul outil |
