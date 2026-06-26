from flask import Blueprint

from controllers import support_controller
from routes.guards import login_required

support_bp = Blueprint("support", __name__, url_prefix="/assistance")
support_bp.add_url_rule("/", "index", login_required(support_controller.index))
support_bp.add_url_rule("/reclamation", "store_ticket", login_required(support_controller.store_ticket), methods=["POST"])
