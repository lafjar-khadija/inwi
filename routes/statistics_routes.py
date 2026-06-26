from flask import Blueprint

from controllers import statistics_controller
from routes.guards import login_required

statistics_bp = Blueprint("statistics", __name__, url_prefix="/statistiques")
statistics_bp.add_url_rule("/", "index", login_required(statistics_controller.index))
