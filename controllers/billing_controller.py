from flask import flash, redirect, render_template, request, send_file, session, url_for

from models import Bill, Payment
from services.billing_service import generate_bill_pdf, pay_bill


def index():
    bills = Bill.query.filter_by(user_id=session["user_id"]).order_by(Bill.due_date.desc()).all()
    payments = Payment.query.filter_by(user_id=session["user_id"]).order_by(Payment.paid_at.desc()).all()
    return render_template("billing/index.html", bills=bills, payments=payments)


def details(bill_id):
    bill = Bill.query.filter_by(id=bill_id, user_id=session["user_id"]).first_or_404()
    return render_template("billing/details.html", bill=bill)


def pay(bill_id):
    _, message = pay_bill(session["user_id"], bill_id, request.form["method"])
    flash(message, "success")
    return redirect(url_for("billing.index"))


def download_pdf(bill_id):
    bill = Bill.query.filter_by(id=bill_id, user_id=session["user_id"]).first_or_404()
    return send_file(
        generate_bill_pdf(bill),
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"facture-{bill.bill_number}.pdf",
    )
