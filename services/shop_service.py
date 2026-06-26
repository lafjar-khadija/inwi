from models import Category, Product


def search_products(query=None, category_id=None):
    products = Product.query.filter_by(is_active=True)
    if query:
        like = f"%{query}%"
        products = products.filter((Product.name.like(like)) | (Product.brand.like(like)))
    if category_id:
        products = products.filter_by(category_id=category_id)
    return products.order_by(Product.name.asc()).all()


def list_categories():
    return Category.query.order_by(Category.name.asc()).all()
