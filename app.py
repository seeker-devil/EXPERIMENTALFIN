from flask import Flask, render_template, session, redirect, url_for, request, flash
from models import db, Producto, Cliente, Direccion, Pedido, DetallePedido
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "clave-secreta-demo"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tienda.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


def obtener_carrito_detallado():
    carrito = session.get("carrito", {})
    items_carrito = []
    total = 0

    for id_producto, cantidad in carrito.items():
        producto = Producto.query.get(int(id_producto))
        if producto:
            subtotal = producto.precio * cantidad
            total += subtotal

            items_carrito.append({
                "id_producto": producto.id_producto,
                "nombre": producto.nombre,
                "precio": producto.precio,
                "cantidad": cantidad,
                "subtotal": subtotal
            })

    cantidad_carrito = sum(item["cantidad"] for item in items_carrito)
    return items_carrito, total, cantidad_carrito


def obtener_usuario_actual():
    id_cliente = session.get("id_cliente")
    if id_cliente:
        return Cliente.query.get(id_cliente)
    return None


@app.route("/")
def inicio():
    productos = Producto.query.all()
    items_carrito, total_carrito, cantidad_carrito = obtener_carrito_detallado()
    usuario = obtener_usuario_actual()

    return render_template(
        "index.html",
        productos=productos,
        items_carrito=items_carrito,
        total_carrito=total_carrito,
        cantidad_carrito=cantidad_carrito,
        usuario=usuario
    )


@app.route("/registro", methods=["GET", "POST"])
def registro():
    usuario = obtener_usuario_actual()

    if request.method == "POST":
        cedula = request.form.get("cedula", "").strip()
        nombres = request.form.get("nombres", "").strip()
        apellidos = request.form.get("apellidos", "").strip()
        telefono = request.form.get("telefono", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "").strip()

        if not cedula or not nombres or not apellidos or not email or not password:
            flash("Completa todos los campos obligatorios.")
            return redirect(url_for("registro"))

        existe_cedula = Cliente.query.filter_by(cedula=cedula).first()
        existe_email = Cliente.query.filter_by(email=email).first()

        if existe_cedula:
            flash("La cédula ya está registrada.")
            return redirect(url_for("registro"))

        if existe_email:
            flash("El email ya está registrado.")
            return redirect(url_for("registro"))

        nuevo_cliente = Cliente(
            cedula=cedula,
            nombres=nombres,
            apellidos=apellidos,
            telefono=telefono,
            email=email,
            password_hash=generate_password_hash(password)
        )

        db.session.add(nuevo_cliente)
        db.session.commit()

        session["id_cliente"] = nuevo_cliente.id_cliente
        flash("Registro exitoso. Ya iniciaste sesión.")
        return redirect(url_for("inicio"))

    return render_template("registro.html", usuario=usuario)


@app.route("/login", methods=["GET", "POST"])
def login():
    usuario = obtener_usuario_actual()

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "").strip()

        cliente = Cliente.query.filter_by(email=email).first()

        if cliente and check_password_hash(cliente.password_hash, password):
            session["id_cliente"] = cliente.id_cliente
            flash("Sesión iniciada correctamente.")
            return redirect(url_for("inicio"))
        else:
            flash("Email o contraseña incorrectos.")
            return redirect(url_for("login"))

    return render_template("login.html", usuario=usuario)


@app.route("/logout")
def logout():
    session.pop("id_cliente", None)
    flash("Sesión cerrada.")
    return redirect(url_for("inicio"))


@app.route("/agregar/<int:id_producto>")
def agregar_al_carrito(id_producto):
    producto = Producto.query.get_or_404(id_producto)

    carrito = session.get("carrito", {})
    id_str = str(producto.id_producto)

    if id_str in carrito:
        carrito[id_str] += 1
    else:
        carrito[id_str] = 1

    session["carrito"] = carrito
    return redirect(url_for("inicio"))


@app.route("/vaciar")
def vaciar_carrito():
    session["carrito"] = {}
    return redirect(url_for("inicio"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    items_carrito, total_carrito, cantidad_carrito = obtener_carrito_detallado()
    usuario = obtener_usuario_actual()

    if not items_carrito:
        flash("Tu carrito está vacío.")
        return redirect(url_for("inicio"))

    if not usuario:
        flash("Debes iniciar sesión para continuar con la compra.")
        return redirect(url_for("login"))

    if request.method == "POST":
        provincia = request.form.get("provincia", "").strip()
        ciudad = request.form.get("ciudad", "").strip()
        calle_principal = request.form.get("calle_principal", "").strip()
        calle_secundaria = request.form.get("calle_secundaria", "").strip()

        if not provincia or not ciudad or not calle_principal:
            flash("Completa los datos obligatorios de dirección.")
            return redirect(url_for("checkout"))

        direccion = Direccion(
            provincia=provincia,
            ciudad=ciudad,
            calle_principal=calle_principal,
            calle_secundaria=calle_secundaria,
            id_cliente=usuario.id_cliente
        )
        db.session.add(direccion)
        db.session.flush()

        subtotal_pedido = total_carrito
        costo_envio = 0
        total_pedido = subtotal_pedido + costo_envio

        pedido = Pedido(
            fecha_pedido=datetime.utcnow(),
            estado="pendiente",
            subtotal=subtotal_pedido,
            costo_envio=costo_envio,
            total=total_pedido,
            id_cliente=usuario.id_cliente
        )
        db.session.add(pedido)
        db.session.flush()

        for item in items_carrito:
            detalle = DetallePedido(
                id_pedido=pedido.id_pedido,
                id_producto=item["id_producto"],
                cantidad=item["cantidad"],
                precio_unitario=item["precio"],
                subtotal=item["subtotal"]
            )
            db.session.add(detalle)

        db.session.commit()

        session["carrito"] = {}
        return redirect(url_for("pedido_exitoso", id_pedido=pedido.id_pedido))

    return render_template(
        "checkout.html",
        items_carrito=items_carrito,
        total_carrito=total_carrito,
        cantidad_carrito=cantidad_carrito,
        usuario=usuario
    )


@app.route("/pedido-exitoso/<int:id_pedido>")
def pedido_exitoso(id_pedido):
    usuario = obtener_usuario_actual()
    pedido = Pedido.query.get_or_404(id_pedido)
    return render_template("pedido_exitoso.html", pedido=pedido, usuario=usuario)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)