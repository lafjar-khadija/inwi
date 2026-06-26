import io
from uuid import uuid4

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from config import Config
from extensions import db
from models import Bill, Payment
from services.notification_service import create_notification


def pay_bill(user_id, bill_id, method):
    bill = Bill.query.filter_by(id=bill_id, user_id=user_id).first_or_404()
    if bill.status == "paid":
        return None, "Facture deja payee."

    payment = Payment(
        user_id=user_id,
        bill_id=bill.id,
        amount=bill.amount,
        method=method,
        reference=f"PAY-{uuid4().hex[:10].upper()}",
    )
    bill.status = "paid"
    db.session.add(payment)
    db.session.commit()
    create_notification(user_id, "Paiement confirme", f"La facture {bill.bill_number} est payee.", "success")
    return payment, "Paiement effectue avec succes."


def generate_bill_pdf(bill):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    pdf.setTitle(f"Facture {bill.bill_number}")
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(60, 780, f"Facture {Config.APP_NAME}")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(60, 735, f"Numero: {bill.bill_number}")
    pdf.drawString(60, 710, f"Client: {bill.user.full_name}")
    pdf.drawString(60, 685, f"Periode: {bill.period_label}")
    pdf.drawString(60, 660, f"Montant: {bill.amount} MAD")
    pdf.drawString(60, 635, f"Echeance: {bill.due_date}")
    pdf.drawString(60, 610, f"Statut: {bill.status}")
    pdf.showPage()
    pdf.save()
    buffer.seek(0)
    return buffer
