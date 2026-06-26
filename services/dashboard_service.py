from models import Bill, Notification, Recharge, Subscription, UsageRecord


def get_dashboard_data(user_id):
    subscription = Subscription.query.filter_by(user_id=user_id, status="active").first()
    usage = UsageRecord.query.filter_by(user_id=user_id).order_by(UsageRecord.period_end.desc()).first()
    recent_recharges = Recharge.query.filter_by(user_id=user_id).order_by(Recharge.created_at.desc()).limit(5).all()
    unpaid_bills = Bill.query.filter_by(user_id=user_id, status="unpaid").order_by(Bill.due_date.asc()).all()
    notifications = Notification.query.filter_by(user_id=user_id).order_by(Notification.created_at.desc()).limit(5).all()
    return {
        "subscription": subscription,
        "usage": usage,
        "recent_recharges": recent_recharges,
        "unpaid_bills": unpaid_bills,
        "notifications": notifications,
    }
