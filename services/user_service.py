from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db
from models import Bill, Payment, Recharge, SupportTicket, User


def update_profile(user_id, form):
    user = User.query.get_or_404(user_id)
    user.full_name = form["full_name"]
    user.phone = form["phone"]
    user.address = form.get("address")
    db.session.commit()
    return user


def update_profile_photo(user_id, filename):
    user = User.query.get_or_404(user_id)
    user.profile_photo = filename
    db.session.commit()
    return user


def get_user_badge(user_id):
    total_recharges = sum(item.amount for item in Recharge.query.filter_by(user_id=user_id).all())
    if total_recharges >= 300:
        return "Gold"
    if total_recharges >= 100:
        return "Silver"
    return "Bronze"


def change_password(user_id, current_password, new_password):
    user = User.query.get_or_404(user_id)
    if not check_password_hash(user.password_hash, current_password):
        return False
    user.password_hash = generate_password_hash(new_password)
    db.session.commit()
    return True


def get_user_history(user_id):
    return {
        "recharges": Recharge.query.filter_by(user_id=user_id).order_by(Recharge.created_at.desc()).limit(10).all(),
        "payments": Payment.query.filter_by(user_id=user_id).order_by(Payment.paid_at.desc()).limit(10).all(),
        "tickets": SupportTicket.query.filter_by(user_id=user_id).order_by(SupportTicket.created_at.desc()).limit(10).all(),
        "bills": Bill.query.filter_by(user_id=user_id).order_by(Bill.created_at.desc()).limit(10).all(),
    }
