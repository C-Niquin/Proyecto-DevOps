# Operación: despliegue, rollback, monitoreo y costos

Reemplaza `equipoN` por el nombre de tu equipo y `<ID-CUENTA>` por el de tu cuenta AWS.

## Etiquetas de imagen

| Dónde | Etiqueta | Quién la crea |
|---|---|---|
| GHCR | `<número de ejecución>` y `latest` | trabajo `publicar` |
| ECR (manual) | `v1-<commit>` | Infraestructura, a mano |
| ECR (pipeline) | `ci-<número de ejecución>` | trabajo `desplegar` |

El número de ejecución dice qué código hay dentro de cada imagen.

## Despliegue

Cada push a `main` ejecuta: pruebas → compose → publicar (GHCR) → desplegar (ECR + Lambda).
`desplegar` solo corre en `main` y solo si existe la variable `AWS_ROLE_ARN`. Un Pull Request nunca despliega.

## Rollback

Hay dos redes de seguridad: las pruebas antes de fusionar (falla controlada) y el rollback después de desplegar.

### Con el workflow (recomendado)
1. Mira las etiquetas disponibles:
   ```bash
   aws ecr describe-images --repository-name equipoN-api \
     --query "sort_by(imageDetails,&imagePushedAt)[].imageTags"
   ```
2. En GitHub: Actions › **Rollback** › Run workflow › etiqueta (p. ej. `ci-12`) y servicio (`api`, `web` o `ambos`).
3. Verifica la insignia de versión en el panel.

### A mano
```bash
REG=<ID-CUENTA>.dkr.ecr.us-east-1.amazonaws.com
aws lambda update-function-code --function-name equipoN-api --image-uri $REG/equipoN-api:<etiqueta-anterior>
aws lambda wait function-updated --function-name equipoN-api
```

Después del rollback, corrige el código por Pull Request y vuelve a desplegar.

## Aprobación antes de producción

1. Settings › Environments › New environment: `produccion` › Required reviewers (otra persona).
2. En `ci.yml`, descomenta `environment: produccion` en el trabajo `desplegar`.
3. Verifica con el docente que el rol OIDC `equipoN-deploy` acepta el subject
   `repo:<org>/<repo>:environment:produccion`; si solo acepta la rama `main`, el despliegue fallará.

## Monitoreo

```bash
aws logs tail /aws/lambda/equipoN-api --follow
aws logs tail /aws/lambda/equipoN-web --follow
```

En la consola de AWS: Lambda › tu función › **Monitor** (invocaciones, errores, duración).
En local: `docker compose logs -f api`.

## Costos

- **Lambda y ECR:** cobran por uso y por almacenamiento; con poco tráfico casi no cuestan.
- **RDS:** cobra por hora encendida (se apaga sola a medianoche).
- Consola de AWS › Billing › **Cost Explorer**: filtra por el mes actual y por servicio.
- Hay alertas de presupuesto al 50, 80 y 100 % del tope del curso.
