from flask import Blueprint, render_template, request, redirect
from app import db
from app.models import Cliente

bp_clientes = Blueprint(
    "clientes",
    __name__,
    template_folder="templates/clientes"
)

@bp_clientes.route("/")
def index():
    clientes = Cliente.query.all()
    return render_template("clientes/index.html", clientes=clientes)

@bp_clientes.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nuevo = Cliente(
            nombre=request.form["nombre"],
            telefono=request.form["telefono"]
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect("/clientes")

    return render_template("clientes/create.html")