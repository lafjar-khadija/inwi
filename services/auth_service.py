from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db
from models import User


def register_user(form):
    if User.query.filter((User.email == form["email"]) | (User.phone == form["phone"])).first():
        return None, "Email ou telephone deja utilise."

    user = User(
        full_name=form["full_name"],
        email=form["email"],
        phone=form["phone"],
        address=form.get("address"),
        password_hash=generate_password_hash(form["password"]),
    )
    db.session.add(user)
    db.session.commit()
    return user, "Compte cree avec succes."


def authenticate(email, password):
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return None
    return user
