from flask import Flask

app = Flask(__name__)

def _msg():
    return "¡Hola Mundo desde Flask!"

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