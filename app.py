from flask import Flask, render_template
from uuid import UUID

app = Flask(__name__)

@app.route('/')
def home():
    first_name = "Cláudio"
    last_name= "Fernandes de Mattos"
    course = ["Python", "Flask", "Django", "FastApi"]
    city = "Guaporé"
    price = 500
    return render_template("index.html", first_name=first_name, last_name=last_name, course=course, city=city, price=price)

if __name__ == "__main__":
    app.run(host= '127.0.0.1', port= 5555, debug= True)