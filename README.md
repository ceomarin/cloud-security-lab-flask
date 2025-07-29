# cloud-security-lab-flask
Este proyecto contiene una aplicación construida con Docker, gestionada a través de Jenkins. Incluye configuraciones para Nginx y pruebas automatizadas.
## Estructura del Proyecto
```bash
.
├── Jenkinsfile # Archivo de configuración para Jenkins
├── README.md # Documentación del proyecto
├── cosign # Herramienta para la firma de imágenes
├── docker-compose.yml # Configuración de servicios
├── nginx # Configuraciones de Nginx
│ ├── Dockerfile # Dockerfile para Nginx
│ └── default.conf # Configuración de Nginx
├── service # Código fuente del servicio
│ ├── Dockerfile # Dockerfile para el servicio
│ ├── reports # Reportes de pruebas py
│ ├── requirements.txt # Dependencias del servicio
│ ├── source # Código fuente del servicio
│ │ ├── init.py # Inicializador del paquete
│ │ └── service.py # Lógica del servicio
│ └── tests # Pruebas del servicio
│  ├── init.py # Inicializador del paquete de pruebas
│  └── test_app.py # Pruebas de la aplicación
└── sonar-project.properties # Configuración SonarQube
```

## Tabla de Contenidos

- [Características](#características)
- [Tecnologías Utilizadas](#tecnologías-utilizadas)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Uso](#uso)

## Características

- API simple con múltiples rutas.
- Análisis de código estático con SonarQube.
- Escaneo de seguridad de imágenes Docker con Trivy.

## Tecnologías Utilizadas

- Flask
- Docker
- Docker Compose
- Jenkins
- SonarQube
- Trivy
- pytest

## Requisitos

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/)
- [Jenkins](https://www.jenkins.io/doc/book/installing/)
- [Python](https://www.python.org/downloads/) (versión 3.6 o superior)

## Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/ceomarin/cloud-security-lab-flask.git
   cd cloud-security-lab-flask
   ```
   
2. Construye los contenedores usando Docker Compose:
    ```bash
    docker-compose up --build
    ```
3. Accede a la aplicación en http://localhost:8080

## Uso
Los reportes de pruebas se generan automáticamente y se encuentran en la carpeta service/reports.
Configura Jenkins para ejecutar el Jenkinsfile y automatizar el proceso de construcción y pruebas.

## Configuración de Docker Compose

El proyecto utiliza Docker Compose para definir y ejecutar múltiples contenedores. A continuación se describen los servicios definidos en el archivo `docker-compose.yml`:

### Servicios
---

#### app

- **Descripción**: Contenedor principal que ejecuta la aplicación Flask.
- **Construcción**: Se construye a partir del Dockerfile en `./service` usando la etapa `production`.
- **Nombre del contenedor**: `flask_app`
- **Puertos**: 
  - Mapea el puerto `8000` del contenedor al puerto `8000` del host.
- **Volúmenes**: 
  - Mapea `./service/source` al directorio `/app/source` dentro del contenedor para desarrollo.
  - Mapea `./service/reports` al directorio `/app/reports` para almacenar informes.
- **Redes**: Se conecta a la red `app-network`.
---
#### test

- **Descripción**: Contenedor que ejecuta pruebas automatizadas.
- **Construcción**: Se construye a partir del Dockerfile en `./service` usando la etapa `test`.
- **Nombre del contenedor**: `flask_test`
- **Redes**: Se conecta a la red `app-network`.
---
#### nginx

- **Descripción**: Contenedor que ejecuta Nginx como servidor proxy.
- **Construcción**: Se construye a partir del Dockerfile en `./nginx`.
- **Nombre del contenedor**: `nginx`
- **Puertos**: 
  - Mapea el puerto `80` del contenedor al puerto `80` del host.
- **Volúmenes**: 
  - Mapea `nginx_logs` para almacenar logs de Nginx.
  - Mapea `./nginx/default.conf` al archivo de configuración de Nginx dentro del contenedor.
- **Redes**: Se conecta a la red `app-network`.
---

### Volúmenes

- **nginx_logs**: Volume para almacenar los logs generados por Nginx.

### Redes

- **app-network**: Red personalizada para la comunicación entre los contenedores de la aplicación.
---
Esto construirá las imágenes y levantará los contenedores. Accede a la aplicación en http://localhost:8000 y a Nginx en http://localhost.

### Notas
- La sección de reinicio del contenedor app está comentada. Puedes habilitarla descomentando la línea restart: unless-stopped si deseas que el contenedor se reinicie automáticamente en caso de fallo.
- La opción depends_on para el contenedor nginx está comentada. Puedes habilitarla si quieres que Nginx dependa del contenedor app para su inicio.

Asegúrate de revisar y ajustar cualquier detalle según las necesidades específicas de tu proyecto. ¡Espero que esto te sea útil!

## Configuración de Nginx (`default.conf`)

Este archivo de configuración define cómo Nginx manejará las solicitudes entrantes. A continuación se detalla su contenido y propósito:

---

## Esta documentación está en desarrollo y se actualizará con más detalles sobre:

- Implementación de pruebas automatizadas.
- Pruebas PostMan.
- Mejores prácticas de seguridad y despliegue.

Mantente atento a las actualizaciones y contribuciones adicionales. ¡Gracias por tu interés en este proyecto!
