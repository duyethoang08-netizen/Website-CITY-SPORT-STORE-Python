from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session
from database import connect, init_db
app = Flask(__name__)
app.secret_key = "mcfc_store_demo_key"  # Đổi khóa này nếu triển khai thực tế.
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "mcfc123"  # Tài khoản demo.
# Kiểm tra đăng nhập trước khi truy cập các trang quản trị.
def admin_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapper


# Lấy dữ liệu sản phẩm từ biểu mẫu thêm/sửa.
def product_form_data():
    name = request.form.get("name", "").strip()
    price = request.form.get("price", type=int)
    image = request.form.get("image", "").strip()

    if not name or not image or price is None or price <= 0:
        return None
    return name, price, image


@app.route("/")
def home():
    keyword = request.args.get("q", "").strip()

    with connect() as db:
        products = db.execute(
            "SELECT * FROM products WHERE name LIKE ? ORDER BY id DESC",
            (f"%{keyword}%",)
        ).fetchall()

    return render_template("index.html", products=products, keyword=keyword)


@app.route("/product/<int:id>")
def detail(id):
    with connect() as db:
        product = db.execute(
            "SELECT * FROM products WHERE id = ?", (id,)
        ).fetchone()

    if product is None:
        return "Không tìm thấy sản phẩm!", 404
    return render_template("detail.html", product=product)


@app.route("/cart/add/<int:id>", methods=["POST"])
def add_cart(id):
    with connect() as db:
        product = db.execute(
            "SELECT id FROM products WHERE id = ?", (id,)
        ).fetchone()

    if product is None:
        return "Không tìm thấy sản phẩm!", 404

    cart = session.get("cart", {})
    key = str(id)
    cart[key] = min(cart.get(key, 0) + 1, 99)
    session["cart"] = cart
    return redirect(url_for("view_cart"))


@app.route("/cart")
def view_cart():
    cart = session.get("cart", {})
    items = []

    with connect() as db:
        for product_id, quantity in cart.items():
            product = db.execute(
                "SELECT * FROM products WHERE id = ?", (product_id,)
            ).fetchone()

            if product and isinstance(quantity, int) and quantity > 0:
                items.append({
                    "product": product,
                    "quantity": quantity,
                    "subtotal": product["price"] * quantity
                })

    total = sum(item["subtotal"] for item in items)
    return render_template("cart.html", items=items, total=total)


@app.route("/cart/update/<int:id>", methods=["POST"])
def update_cart(id):
    quantity = request.form.get("quantity", type=int)
    cart = session.get("cart", {})

    if quantity is None:
        return redirect(url_for("view_cart"))

    if quantity <= 0:
        cart.pop(str(id), None)
    else:
        cart[str(id)] = min(quantity, 99)

    session["cart"] = cart
    return redirect(url_for("view_cart"))


@app.route("/cart/remove/<int:id>", methods=["POST"])
def remove_cart(id):
    cart = session.get("cart", {})
    cart.pop(str(id), None)
    session["cart"] = cart
    return redirect(url_for("view_cart"))


@app.route("/checkout", methods=["POST"])
def checkout():
    cart = session.get("cart", {})
    customer = request.form.get("customer", "").strip()

    if not cart or not customer:
        return redirect(url_for("view_cart"))

    order_items = []
    total = 0

    with connect() as db:
        for product_id, quantity in cart.items():
            if not isinstance(quantity, int) or quantity <= 0:
                continue

            product = db.execute(
                "SELECT * FROM products WHERE id = ?", (product_id,)
            ).fetchone()
            if product is None:
                continue

            quantity = min(quantity, 99)
            total += product["price"] * quantity
            order_items.append((product, quantity))

        if not order_items:
            return redirect(url_for("view_cart"))

        cursor = db.execute(
            "INSERT INTO orders (customer, total) VALUES (?, ?)",
            (customer, total)
        )
        order_id = cursor.lastrowid

        db.executemany(
            """INSERT INTO order_items
               (order_id, product_id, quantity, price)
               VALUES (?, ?, ?, ?)""",
            [
                (order_id, product["id"], quantity, product["price"])
                for product, quantity in order_items
            ]
        )

    session["cart"] = {}
    return render_template("success.html", order_id=order_id, total=total)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("admin"))

        return render_template("login.html", error="Sai tài khoản hoặc mật khẩu!")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("login"))


@app.route("/admin")
@admin_required
def admin():
    with connect() as db:
        products = db.execute(
            "SELECT * FROM products ORDER BY id DESC"
        ).fetchall()
        orders = db.execute(
            "SELECT * FROM orders ORDER BY id DESC"
        ).fetchall()
        stats = db.execute(
            """SELECT
                   (SELECT COUNT(*) FROM products) AS total_products,
                   (SELECT COUNT(*) FROM orders) AS total_orders,
                   (SELECT COALESCE(SUM(total), 0) FROM orders) AS revenue"""
        ).fetchone()

    return render_template(
        "admin.html",
        products=products,
        orders=orders,
        total_products=stats["total_products"],
        total_orders=stats["total_orders"],
        revenue=stats["revenue"]
    )


@app.route("/admin/order/<int:id>")
@admin_required
def order_detail(id):
    with connect() as db:
        order = db.execute(
            "SELECT * FROM orders WHERE id = ?", (id,)
        ).fetchone()

        if order is None:
            return "Không tìm thấy đơn hàng!", 404

        items = db.execute(
            """SELECT order_items.product_id, order_items.quantity,
                      order_items.price, products.name
               FROM order_items
               LEFT JOIN products ON order_items.product_id = products.id
               WHERE order_items.order_id = ?""",
            (id,)
        ).fetchall()

    return render_template("order_detail.html", order=order, items=items)


@app.route("/admin/add", methods=["POST"])
@admin_required
def add_product():
    data = product_form_data()
    if data is None:
        return redirect(url_for("admin"))

    with connect() as db:
        db.execute(
            "INSERT INTO products (name, price, image) VALUES (?, ?, ?)",
            data
        )
    return redirect(url_for("admin"))


@app.route("/admin/edit/<int:id>", methods=["POST"])
@admin_required
def edit_product(id):
    data = product_form_data()
    if data is None:
        return redirect(url_for("admin"))

    with connect() as db:
        db.execute(
            "UPDATE products SET name = ?, price = ?, image = ? WHERE id = ?",
            (*data, id)
        )
    return redirect(url_for("admin"))


@app.route("/admin/delete/<int:id>", methods=["POST"])
@admin_required
def delete_product(id):
    with connect() as db:
        db.execute("DELETE FROM products WHERE id = ?", (id,))
    return redirect(url_for("admin"))


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=False)
