from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app

login_bp = Blueprint("login", __name__)


@login_bp.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == current_app.config["ADMIN_USERNAME"] and password == current_app.config["ADMIN_PASSWORD"]:
            session["admin_logged_in"] = True
            flash("Login berhasil.", "success")
            return redirect(url_for("dashboard.dashboard"))
        flash("Username atau password salah.", "error")
    return render_template("admin/login.html")


@login_bp.route("/admin/logout")
def logout():
    session.clear()
    flash("Logout berhasil.", "success")
    return redirect(url_for("login.login"))
