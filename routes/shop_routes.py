from flask import Blueprint

from controllers import shop_controller
from routes.guards import login_required

shop_bp = Blueprint("shop", __name__, url_prefix="/boutique")
shop_bp.add_url_rule("/", "index", login_required(shop_controller.index))
