from flask import render_template, session

from services.statistics_service import get_statistics


def index():
    stats = get_statistics(session["user_id"])
    return render_template("statistics/index.html", **stats)
