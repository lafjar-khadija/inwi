from flask import redirect, render_template, session, url_for

from models import Notification
from services.notification_service import mark_all_read


def index():
    notifications = Notification.query.filter_by(user_id=session["user_id"]).order_by(Notification.created_at.desc()).all()
    return render_template("notifications/index.html", notifications=notifications)


def read_all():
    mark_all_read(session["user_id"])
    return redirect(url_for("notifications.index"))
