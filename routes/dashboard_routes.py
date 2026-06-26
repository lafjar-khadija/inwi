from flask import Blueprint

from controllers import dashboard_controller
from routes.guards import login_required

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")
dashboard_bp.add_url_rule("/", "dashboard", login_required(dashboard_controller.dashboard))
