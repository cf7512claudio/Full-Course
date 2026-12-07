from flask import Flask, request
from uuid import UUID

app = Flask(__name__)

@app.route('/')
def index():
    return "<h1>Flask Python Full Course - Hello World!!!</h1>"

@app.route('/search')
def search():
    name = request.args.get("name", "Visitante")
    course = request.args.get("course", "Curso não informado")
    return f"<h2>{name} está cursando: {course}.</h2>"

@app.route('/about')
def about():
    return "<h1>Sobre Nós</h1>"

@app.route('/contact')
def contact():
    return "<h1>Contato</h1>"

# Dynamic Routes
@app.route('/users')
def users():
    return "<h1>Usuários</h1>"

# @app.route('/user/<name>')
# def user(name):
#     return f"<h3>Usuário {name} conectado!</h3>"

# URL Converters
@app.route('/user/<int:id>')
def user(id):
    return f"<h3>Usuário ID: {id} </h3>"

@app.route('/price/<float:amount>')
def price(amount):
    return f"<h3>Preço: {amount} </h3>"

@app.route('/username/<string:name>')
def username(name):
    return f"<h3>Nome de usuário: {name} </h3>"

@app.route('/files/<path:file_path>')
def files(file_path):
    return f"<h2>{file_path}</h2>"

@app.route('/studentid/<uuid:user_id>')
def student_id(user_id):
    return f"<h2>Estudante ID: {str(user_id)}</h2>"

# Multiple Dynamic Parameters
@app.route('/student/<name>/<course>')
def student(name, course):
    return f"<h2>Aluno: {name} | Curso: {course} </h2>"


# Query Parameters


if __name__ == "__main__":
    app.run(host= '127.0.0.1', port= 5555, debug= True)