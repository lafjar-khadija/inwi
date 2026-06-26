from decimal import Decimal
from uuid import uuid4

from extensions import db
from models import Recharge, RechargeType, User
from services.notification_service import create_notification


def list_recharge_types():
    return RechargeType.query.filter_by(is_active=True).all()


def create_recharge(user_id, recharge_type_id, amount):
    user = User.query.get(user_id)
    recharge_type = RechargeType.query.get(recharge_type_id)
    amount = Decimal(str(amount))
    recharge = Recharge(
        user_id=user_id,
        recharge_type_id=recharge_type_id,
        amount=amount,
        reference=f"RCH-{uuid4().hex[:10].upper()}",
    )
    user.balance += amount
    db.session.add(recharge)
    db.session.commit()
    create_notification(
        user_id,
        "Recharge confirmee",
        f"Votre recharge {recharge_type.name} de {amount} MAD a ete confirmee.",
        "success",
    )
    return recharge
