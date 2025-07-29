FROM nginx:stable-alpine

# Crear un usuario y grupo no root
RUN addgroup -S nginxgroup && adduser -S nginxuser -G nginxgroup

# Actualizar apk
RUN apk update && apk upgrade && \
    apk add --no-cache bash && \
    rm -rf /var/cache/apk/*

# Crear directorios de caché y establecer permisos
RUN mkdir -p /var/cache/nginx/client_temp /var/cache/nginx/proxy_temp /run && \
    chown -R nginxuser:nginxgroup /var/cache/nginx /run

# Copiar la configuración de Nginx
COPY default.conf /etc/nginx/conf.d/default.conf

# Cambiar el propietario de la configuración de Nginx
RUN chown -R nginxuser:nginxgroup /etc/nginx/conf.d

# Usar el usuario no root
USER nginxuser

# Comando para mantener Nginx en primer plano
CMD ["nginx", "-g", "daemon off;"]