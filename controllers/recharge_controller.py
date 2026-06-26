from flask import flash, redirect, render_template, request, session, url_for

from models import Recharge
from services.recharge_service import create_recharge, list_recharge_types


def index():
    types = list_recharge_types()
    history = Recharge.query.filter_by(user_id=session["user_id"]).order_by(Recharge.created_at.desc()).all()
    return render_template("recharges/index.html", types=types, history=history)


def store():
    create_recharge(session["user_id"], int(request.form["recharge_type_id"]), float(request.form["amount"]))
    flash("Recharge confirmee.", "success")
    return redirect(url_for("recharges.index"))
