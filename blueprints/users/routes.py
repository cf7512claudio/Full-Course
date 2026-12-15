from flask import Blueprint, render_template

users_bp = Blueprint("users", __name__, url_prefix= "/users", template_folder="templates")

@users_bp.route('/')
def users():
    return render_template("users.html")

@users_bp.route('/profile')
def profile():
    return render_template("profile.html")