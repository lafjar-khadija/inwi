from flask import Blueprint

from controllers import profile_controller
from routes.guards import login_required

profile_bp = Blueprint("profile", __name__, url_prefix="/profil")
profile_bp.add_url_rule("/", "index", login_required(profile_controller.index))
profile_bp.add_url_rule("/modifier", "update", login_required(profile_controller.update), methods=["POST"])
profile_bp.add_url_rule("/mot-de-passe", "password", login_required(profile_controller.password), methods=["POST"])
profile_bp.add_url_rule("/photo", "upload_photo", login_required(profile_controller.upload_photo), methods=["POST"])
