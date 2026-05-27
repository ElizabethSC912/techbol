from flask import Blueprint, render_template, request, redirect
from app import db
from app.models import Producto

bp_productos = Blueprint(
    "productos",
    __name__,
    template_folder="templates/productos"
)

@bp_productos.route("/")
def index():
    productos = Producto.query.all()
    return render_template("productos/index.html", productos=productos)

@bp_productos.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nuevo = Producto(
            nombre=request.form["nombre"],
            precio=request.form["precio"]
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect("/productos")

    return render_template("productos/create.html")