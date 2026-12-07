from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Flask Python Full Course - Hello World!!!</h1>"

@app.route('/about')
def about():
    return "<h1>Sobre Nós</h1>"

@app.route('/contact')
def contact():
    return "<h1>Contato</h1>"


if __name__ == "__main__":
    app.run(host= '127.0.0.1', port= 5555, debug= True)