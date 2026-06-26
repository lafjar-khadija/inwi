from flask import Flask, redirect, send_from_directory, session, url_for

from config import Config
from extensions import db
from models import *
from routes.auth_routes import auth_bp
from routes.billing_routes import billing_bp
from routes.dashboard_routes import dashboard_bp
from routes.notification_routes import notification_bp
from routes.profile_routes import profile_bp
from routes.recharge_routes import recharge_bp
from routes.shop_routes import shop_bp
from routes.statistics_routes import statistics_bp
from routes.support_routes import support_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(recharge_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(shop_bp)
    app.register_blueprint(statistics_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(support_bp)
    app.register_blueprint(notification_bp)

    @app.route("/")
    def index():
        return redirect(url_for("dashboard.dashboard"))

    @app.route("/uploads/<path:filename>")
    def uploaded_file(filename):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    @app.context_processor
    def inject_layout_data():
        branding = {
            "app_name": app.config["APP_NAME"],
            "app_logo": app.config["APP_LOGO"],
            "app_favicon": app.config["APP_FAVICON"],
            "primary_color": app.config["PRIMARY_COLOR"],
            "secondary_color": app.config["SECONDARY_COLOR"],
        }
        if "user_id" not in session:
            return {"branding": branding}
        user = User.query.get(session["user_id"])
        unread_count = Notification.query.filter_by(user_id=session["user_id"], is_read=False).count()
        return {"layout_user": user, "unread_count": unread_count, "branding": branding}

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
