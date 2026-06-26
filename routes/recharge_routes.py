from flask import Blueprint

from controllers import recharge_controller
from routes.guards import login_required

recharge_bp = Blueprint("recharges", __name__, url_prefix="/recharges")
recharge_bp.add_url_rule("/", "index", login_required(recharge_controller.index))
recharge_bp.add_url_rule("/", "store", login_required(recharge_controller.store), methods=["POST"])
