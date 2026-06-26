from flask import render_template, request

from services.shop_service import list_categories, search_products


def index():
    query = request.args.get("q", "")
    category_id = request.args.get("category_id") or None
    products = search_products(query, category_id)
    categories = list_categories()
    return render_template("shop/index.html", products=products, categories=categories, query=query, category_id=category_id)
