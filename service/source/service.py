from flask import Flask, request, jsonify
import logging
import json
import socket
import os
from datetime import datetime

app = Flask(__name__)

# Información de entorno
CONTAINER_NAME = os.environ.get("CONTAINER_NAME", socket.gethostname())
APP_NAME = "flask-app"
ENVIRONMENT = os.environ.get("FLASK_ENV", "development")

# Logger estructurado
class LokiJsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "level": record.levelname,
            "app": APP_NAME,
            "container": CONTAINER_NAME,
            "environment": ENVIRONMENT,
            "message": record.getMessage(),
            "logger": record.name,
        }
        return json.dumps(log_record)

handler = logging.StreamHandler()
handler.setFormatter(LokiJsonFormatter())
app.logger.setLevel(logging.INFO)
app.logger.addHandler(handler)

def _msg():
    return "¡Hola Mundo desde Flask!"

# Logging de cada petición entrante
@app.before_request
def log_request_info():
    app.logger.info(f"request: method={request.method} path={request.path} ip={request.remote_addr}")

# Logging de cada respuesta
@app.after_request
def log_response_info(response):
    app.logger.info(f"response: method={request.method} path={request.path} status={response.status_code}")
    return response

# Logging de errores HTTP conocidos
@app.errorhandler(404)
def not_found_error(e):
    app.logger.warning(f"404 Not Found: path={request.path}")
    return jsonify(error="Recurso no encontrado"), 404

@app.errorhandler(500)
def internal_error(e):
    app.logger.error(f"500 Internal Server Error: {str(e)}")
    return jsonify(error="Error interno del servidor"), 500

# Logging de excepciones no capturadas
@app.errorhandler(Exception)
def unhandled_exception(e):
    app.logger.exception(f"Unhandled Exception: {str(e)}")
    return jsonify(error="Excepción no controlada"), 500

# Rutas de ejemplo
@app.route("/")
def hello():
    return _msg()

@app.route("/hello1")
def hello1():
    return _msg()

@app.route("/hello2")
def hello2():
    return _msg()

@app.route("/hello3")
def hello3():
    return _msg()

@app.route("/hello4")
def hello4():
    return _msg()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
# This file is part of the cloud-security-lab-flask project.