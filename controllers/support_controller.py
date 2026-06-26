from flask import flash, redirect, render_template, request, session, url_for

from models import SupportTicket
from services.support_service import create_ticket, list_faq


def index():
    tickets = SupportTicket.query.filter_by(user_id=session["user_id"]).order_by(SupportTicket.created_at.desc()).all()
    return render_template("support/index.html", faq_items=list_faq(), tickets=tickets)


def store_ticket():
    create_ticket(session["user_id"], request.form)
    flash("Votre reclamation a ete enregistree.", "success")
    return redirect(url_for("support.index"))
