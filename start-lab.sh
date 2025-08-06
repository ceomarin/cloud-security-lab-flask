#!/bin/bash

PLUGIN_NAME="loki"
PLUGIN_FULL_NAME="grafana/loki-docker-driver:latest"

echo "🔍 Verificando si el plugin Loki está instalado..."

# Verifica si el plugin existe
if docker plugin ls --format '{{.Name}}' | grep -q "^${PLUGIN_NAME}:latest$"; then
    echo "✅ El plugin Loki ya está instalado."

    # Verifica si está habilitado
    ENABLED=$(docker plugin ls --filter "name=${PLUGIN_NAME}:latest" --format '{{.Enabled}}')

    if [ "$ENABLED" = "false" ]; then
        echo "🔄 El plugin está instalado pero deshabilitado. Habilitando..."
        docker plugin enable ${PLUGIN_NAME}:latest
        echo "✅ Plugin habilitado."
    else
        echo "🔒 El plugin ya está habilitado."
    fi

else
    echo "📥 Instalando plugin Loki Docker Driver..."
    docker plugin install ${PLUGIN_FULL_NAME} --alias ${PLUGIN_NAME} --grant-all-permissions

    if [ $? -eq 0 ]; then
        echo "✅ Plugin Loki instalado y habilitado correctamente."
    else
        echo "❌ Error al instalar el plugin Loki."
        exit 1
    fi
fi

echo "📦 Estado del plugin Loki:"
docker plugin ls | grep loki

echo "🚀 Levantando servicios con docker-compose..."
docker-compose up -d --build

echo "✅ Servicios iniciados."

echo ""
echo "🌐 Abre tu navegador en: http://localhost:3000"
echo "🔐 Usuario/Contraseña por defecto: admin / admin"
echo "📡 Agrega Loki como fuente de datos en Grafana:"
echo "   Tipo: Loki"
echo "   URL:  http://loki:3100"
echo ""
echo "🕵️ Para ver los logs de servicios como nginx en Grafana, ve a 'Explore'"
echo "📖 Más info: https://grafana.com/docs/loki/latest/"

#echo "📄 Promtail está configurado para leer logs desde /var/lib/docker/containers/*.log"
#echo "   Asegúrate de que el usuario de Docker tenga permisos para leer esos logs."