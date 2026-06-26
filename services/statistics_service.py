from sqlalchemy import func

from models import Bill, Payment, Recharge, UsageRecord


def get_statistics(user_id):
    usage = UsageRecord.query.filter_by(user_id=user_id).order_by(UsageRecord.period_end.desc()).first()
    total_recharges = Recharge.query.with_entities(func.coalesce(func.sum(Recharge.amount), 0)).filter_by(user_id=user_id).scalar()
    total_payments = Payment.query.with_entities(func.coalesce(func.sum(Payment.amount), 0)).filter_by(user_id=user_id).scalar()
    unpaid_total = Bill.query.with_entities(func.coalesce(func.sum(Bill.amount), 0)).filter_by(user_id=user_id, status="unpaid").scalar()
    recharge_rows = (
        Recharge.query.with_entities(func.date(Recharge.created_at), func.sum(Recharge.amount))
        .filter_by(user_id=user_id)
        .group_by(func.date(Recharge.created_at))
        .order_by(func.date(Recharge.created_at))
        .all()
    )
    return {
        "usage": usage,
        "total_recharges": total_recharges,
        "total_payments": total_payments,
        "unpaid_total": unpaid_total,
        "recharge_labels": [str(row[0]) for row in recharge_rows],
        "recharge_values": [float(row[1]) for row in recharge_rows],
    }
