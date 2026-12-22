FROM nginxinc/nginx-unprivileged:1.27-alpine

# Adaptador para correr la MISMA imagen en AWS Lambda (se ignora en Compose)
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:1.1.0 /lambda-adapter /opt/extensions/lambda-adapter
ENV AWS_LWA_PORT=8080

USER root
RUN apk upgrade --no-cache   # parches de seguridad de la base
USER nginx

COPY nginx.conf /etc/nginx/nginx.conf
COPY site.conf.template /etc/nginx/site.conf.template
COPY entrypoint.sh /entrypoint.sh
COPY html/ /usr/share/nginx/html/

# En Compose: http://api:8000/  ·  En Lambda: la URL de la función api
ENV API_URL=http://api:8000/
ARG VERSION=dev
ENV APP_VERSION=$VERSION

EXPOSE 8080
CMD ["sh", "/entrypoint.sh"]
