from extensions import db
from models import FaqItem, SupportTicket
from services.notification_service import create_notification


def list_faq():
    return FaqItem.query.filter_by(is_active=True).order_by(FaqItem.category.asc()).all()


def create_ticket(user_id, form):
    ticket = SupportTicket(
        user_id=user_id,
        subject=form["subject"],
        message=form["message"],
        priority=form.get("priority", "normal"),
    )
    db.session.add(ticket)
    db.session.commit()
    create_notification(user_id, "Reclamation recue", "Votre demande a ete enregistree.", "info")
    return ticket
