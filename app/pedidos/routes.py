from flask import Blueprint, render_template, request, redirect
from app import db
from app.models import Pedido, Producto, Cliente
bp_pedidos = Blueprint("pedidos", __name__)

@bp_pedidos.route("/")
def index():
    pedidos = Pedido.query.all()
    return render_template("pedidos/index.html", pedidos=pedidos)

@bp_pedidos.route("/create", methods=["GET", "POST"])
def create():
    productos = Producto.query.all()
    clientes = Cliente.query.all()

    if request.method == "POST":

        producto = Producto.query.get(int(request.form["producto_id"]))
        cantidad = int(request.form["cantidad"])
        monto = producto.precio * cantidad
        nuevo = Pedido(
            cantidad=cantidad,
            monto=monto,   # 👈 OBLIGATORIO
            cliente_id=int(request.form["cliente_id"]),
            producto_id=int(request.form["producto_id"])
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect("/pedidos")
    return render_template("pedidos/create.html", productos=productos, clientes=clientes)