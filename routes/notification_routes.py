from flask import Blueprint

from controllers import notification_controller
from routes.guards import login_required

notification_bp = Blueprint("notifications", __name__, url_prefix="/notifications")
notification_bp.add_url_rule("/", "index", login_required(notification_controller.index))
notification_bp.add_url_rule("/lues", "read_all", login_required(notification_controller.read_all), methods=["POST"])
