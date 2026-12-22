# Guion de sustentación

Rúbrica (20 puntos): pipeline CI/CD 6 · despliegue controlado y rollback 5 · buenas prácticas 4 · monitoreo y costos 2 · claridad y participación 3.
Hablan todos los roles y todos responden preguntas.

## Antes de empezar
- [ ] `main` actualizado y el último run de `ci.yml` en verde
- [ ] Variables del repo creadas: `AWS_ROLE_ARN`, `EQUIPO`, `URL_PANEL`
- [ ] Lambdas y RDS disponibles; URL del panel abierta en una pestaña
- [ ] Sesión de AWS iniciada (`aws sso login --use-device-code`)
- [ ] Una pestaña con Actions, otra con ECR y otra con Cost Explorer

## Orden de la demostración

| # | Rol | Qué muestra | Rúbrica |
|---|---|---|---|
| 1 | Coordinación | Repo, ramas, Pull Requests revisados por otro rol, plantilla de PR | Buenas prácticas |
| 2 | Desarrollo | Dockerfile: base slim, dependencias antes del código, usuario sin root, `.dockerignore` | Buenas prácticas |
| 3 | Calidad y datos | PR con prueba en rojo → corrección → verde; la base con sus lecturas | Pipeline |
| 4 | Infraestructura | Merge a `main` → pruebas, compose, publicar, desplegar; etiqueta `ci-N` en ECR y cambio visible en la URL | Pipeline |
| 5 | Infraestructura | Aprobación (si está activa) y **rollback** a la versión anterior con el workflow Rollback | Despliegue controlado |
| 6 | Calidad y datos | Logs en vivo (`aws logs tail`) o Monitor de Lambda | Monitoreo |
| 7 | Coordinación | Costo del mes en Cost Explorer: qué cuesta (RDS) y qué casi no (Lambda, ECR) | Costos |
| 8 | Todos | Preguntas | Claridad y participación |

## Preguntas probables
- **¿Por qué una imagen slim?** Pesa unas 8 veces menos y trae solo lo necesario.
- **¿Por qué ese orden de capas?** Lo que cambia poco va arriba; así Docker reutiliza la caché.
- **¿Qué diferencia hay entre falla controlada y rollback?** La primera ocurre antes de fusionar y la ven las pruebas; el segundo, después de desplegar.
- **¿Qué es OIDC y por qué no hay claves?** GitHub pide un pase temporal a AWS; el rol acepta solo este repo; no hay nada que guardar ni filtrar.
- **¿Qué borra `docker compose down -v`?** También los volúmenes: se pierden los datos. Un volumen no es una copia de seguridad.
- **¿Por qué se despliega la misma imagen que se probó?** Para que lo probado sea exactamente lo que corre; no se vuelve a construir.
- **¿Para qué sirve el healthcheck?** Arrancado no es lo mismo que listo: la API espera a que la base esté `healthy`.

## Al terminar
- [ ] Detener o eliminar Codespaces (github.com/codespaces)
- [ ] Confirmar con el docente qué recursos de AWS quedan encendidos
