from flask import Flask, render_template, request, redirect, url_for, flash
from uuid import UUID

app = Flask(__name__)

app.secret_key = "change-this-in-prod"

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

if __name__ == "__main__":
    app.run(host= '127.0.0.1', port= 5555, debug= True)