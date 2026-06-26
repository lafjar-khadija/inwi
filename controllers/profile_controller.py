import os
from uuid import uuid4

from flask import current_app, flash, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename

from models import User
from services.user_service import change_password, get_user_badge, get_user_history, update_profile, update_profile_photo

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}


def index():
    user = User.query.get_or_404(session["user_id"])
    history = get_user_history(user.id)
    badge = get_user_badge(user.id)
    return render_template("profile/index.html", user=user, history=history, badge=badge)


def update():
    update_profile(session["user_id"], request.form)
    flash("Profil mis a jour.", "success")
    return redirect(url_for("profile.index"))


def password():
    ok = change_password(session["user_id"], request.form["current_password"], request.form["new_password"])
    flash("Mot de passe modifie." if ok else "Mot de passe actuel incorrect.", "success" if ok else "danger")
    return redirect(url_for("profile.index"))


def upload_photo():
    file = request.files.get("profile_photo")
    if not file or file.filename == "":
        flash("Aucune photo selectionnee.", "danger")
        return redirect(url_for("profile.index"))

    extension = file.filename.rsplit(".", 1)[-1].lower()
    if extension not in ALLOWED_EXTENSIONS:
        flash("Format non supporte. Utilisez PNG, JPG, JPEG ou WEBP.", "danger")
        return redirect(url_for("profile.index"))

    filename = secure_filename(f"{session['user_id']}-{uuid4().hex}.{extension}")
    os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
    file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))
    update_profile_photo(session["user_id"], filename)
    flash("Photo de profil mise a jour.", "success")
    return redirect(url_for("profile.index"))
