from flask import Blueprint

from controllers import billing_controller
from routes.guards import login_required

billing_bp = Blueprint("billing", __name__, url_prefix="/factures")
billing_bp.add_url_rule("/", "index", login_required(billing_controller.index))
billing_bp.add_url_rule("/<int:bill_id>", "details", login_required(billing_controller.details))
billing_bp.add_url_rule("/<int:bill_id>/payer", "pay", login_required(billing_controller.pay), methods=["POST"])
billing_bp.add_url_rule("/<int:bill_id>/pdf", "download_pdf", login_required(billing_controller.download_pdf))
