# Panel de incubación — proyecto Contenedores DevOps

API (FastAPI) + base de datos (PostgreSQL) + frontend (nginx), empaquetados con Docker,
probados y publicados con GitHub Actions y desplegados en AWS Lambda.

```
web/   frontend nginx (reenvía /api/ a la API)
api/   FastAPI + pytest
compose.yaml          los 3 servicios: web, api, db
.github/workflows/ci.yml   pruebas → compose → publicar (GHCR) → desplegar (AWS)
```

## Ejecutar en local (Codespace o Docker)

```bash
cp .env.ejemplo .env          # cambia la contraseña; .env no se sube a Git
docker compose up -d --build
docker compose ps             # db debe estar (healthy)
```

- Panel: http://localhost:8080
- API: http://localhost:8000/salud · http://localhost:8000/docs
- Adminer (ver la base): http://localhost:8081 — servidor `db`, usuario `postgres`, la contraseña de tu `.env`

```bash
docker compose logs api
docker compose down           # conserva los datos
docker compose down -v        # BORRA los datos (volumen)
```

## Pruebas

```bash
cd api && pip install -r requirements.txt && pytest -q
```

## Flujo de trabajo (reglas del curso)

1. Nadie escribe directo en `main`: rama → commit pequeño → Pull Request revisado por otro rol.
2. Un PR se fusiona solo con los checks en verde.
3. Cada push a `main` publica `ghcr.io/<usuario>/<repo>-api` y `-web` con la etiqueta del número de ejecución y `latest`.

## Variables del repositorio para el despliegue en AWS

En *Settings › Secrets and variables › Actions › Variables* (no son secretos; no hay claves de AWS):

| Variable | Valor |
|---|---|
| `AWS_ROLE_ARN` | ARN del rol `equipoN-deploy` (OIDC). Mientras no exista, el trabajo `desplegar` se omite. |
| `EQUIPO` | `equipoN` (prefijo de ECR y Lambda, p. ej. `equipo1`) |
| `URL_PANEL` | URL pública de la Lambda web, sin `/` final |

Al crear las funciones Lambda, define `API_URL` de la función **web** con la URL de la función **api**.

## Operación y sustentación

- [docs/OPERACION.md](docs/OPERACION.md): etiquetas, rollback (workflow **Rollback** o a mano), aprobación, monitoreo y costos.
- [docs/SUSTENTACION.md](docs/SUSTENTACION.md): guion por rol y preguntas probables.

## Rollback rápido

Actions › **Rollback** › Run workflow › etiqueta de ECR (p. ej. `ci-12`) y servicio. Detalles en `docs/OPERACION.md`.
