from flask import Blueprint

from controllers import auth_controller

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

auth_bp.add_url_rule("/login", "login", auth_controller.login, methods=["GET", "POST"])
auth_bp.add_url_rule("/register", "register", auth_controller.register, methods=["GET", "POST"])
auth_bp.add_url_rule("/logout", "logout", auth_controller.logout)
