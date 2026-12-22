#!/bin/sh
# Genera la configuración en /tmp (en Lambda solo /tmp es escribible) y arranca nginx.
set -e
envsubst '${API_URL} ${APP_VERSION}' < /etc/nginx/site.conf.template > /tmp/site.conf
exec nginx -g 'daemon off;'
