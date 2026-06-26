from flask import flash, redirect, render_template, request, session, url_for

from services.auth_service import authenticate, register_user


def login():
    if request.method == "POST":
        user = authenticate(request.form["email"], request.form["password"])
        if user:
            session["user_id"] = user.id
            session["user_name"] = user.full_name
            flash("Connexion reussie.", "success")
            return redirect(url_for("dashboard.dashboard"))
        flash("Identifiants incorrects.", "danger")
    return render_template("auth/login.html")


def register():
    if request.method == "POST":
        user, message = register_user(request.form)
        flash(message, "success" if user else "danger")
        if user:
            return redirect(url_for("auth.login"))
    return render_template("auth/register.html")


def logout():
    session.clear()
    flash("Deconnexion effectuee.", "info")
    return redirect(url_for("auth.login"))
