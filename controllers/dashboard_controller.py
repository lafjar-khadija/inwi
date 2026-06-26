from flask import render_template, session

from models import User
from services.dashboard_service import get_dashboard_data


def dashboard():
    user = User.query.get_or_404(session["user_id"])
    data = get_dashboard_data(user.id)
    return render_template("dashboard/index.html", user=user, **data)
