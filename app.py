from flask import Flask, render_template, request, redirect, url_for, flash, session
from uuid import UUID
import os
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from blueprints.users.routes import users_bp
from blueprints.products.routes import products_bp

load_dotenv()

app = Flask(__name__)

app.register_blueprint(users_bp)
app.register_blueprint(products_bp)


app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

UPLOAD_FOLDER = os.path.join(app.root_path, "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"),404

@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"),500

@app.route('/login')
def login():
    session["username"] = "ClaudioFernandes"
    return "Login efetuado com sucesso!"

@app.route('/dashboard')
def dashboard():
    username = session.get("username")
    if not username:
        return "Faça Login para acessar o Dashboard!"
    return f"Bem vindo, {username}"

@app.route('/logout')
def logout():
    session.pop("username", None)
    return "Logout efetuado!"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/courses')
def courses():
    return render_template("courses.html")

@app.route('/contact', methods=["GET", "POST"])
def contact():
    username = ""
    email = ""
    age = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        age = request.form.get("age", "").strip()

        if not username:
            flash("O campo NOME é obrigatório!", "danger")
            return redirect(url_for("contact"))
        if not email:
            flash("O campo EMAIL é obrigatório!", "danger")
            return redirect(url_for("contact"))
        if not age:
            flash("O campo IDADE é obrigatório!", "danger")
            return redirect(url_for("contact"))
        if not age.isdigit():
            flash("O campo IDADE deve ser um NÚMERO.", "danger")
            return redirect(url_for("contact"))

        age = int(age)

        flash("Mensagem enviada com sucesso!", "success")

        # return redirect(url_for("contact"))

    return render_template("contact.html", username=username, email=email, age=age)

@app.route('/success')
def success():
    return "Registrado com sucesso!"

@app.route('/upload', methods= ["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("formFile")
        if not file:
                flash("Selecione um arquivo para upload!", "danger")
                return redirect(url_for("upload"))
        if file.filename == "":
                flash("Selecione um arquivo para upload!", "danger")
                return redirect(url_for("upload"))

        filename = secure_filename(file.filename)
        
        file.save(
            os.path.join(UPLOAD_FOLDER, filename)
        )
        
        flash("Arquivo enviado com sucesso!", "success")
        return redirect(url_for("upload"))
        
    return render_template("upload.html")



if __name__ == "__main__":
    app.run(host= '127.0.0.1', port= 5555, debug= True)