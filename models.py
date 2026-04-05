from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Cliente(db.Model):
    id_cliente = db.Column(db.Integer, primary_key=True)
    cedula = db.Column(db.String(20), unique=True, nullable=False)
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


class Categoria(db.Model):
    id_categoria = db.Column(db.Integer, primary_key=True)
    nombre_categoria = db.Column(db.String(100), nullable=False)

    productos = db.relationship("Producto", backref="categoria", lazy=True)


class Producto(db.Model):
    id_producto = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Float, nullable=False)
    requiere_mayoria_edad = db.Column(db.Boolean, default=False)

    id_categoria = db.Column(db.Integer, db.ForeignKey('categoria.id_categoria'))


class Pedido(db.Model):
    id_pedido = db.Column(db.Integer, primary_key=True)
    fecha_pedido = db.Column(db.DateTime, default=datetime.utcnow)
    estado = db.Column(db.String(50), default="pendiente")
    subtotal = db.Column(db.Float)
    costo_envio = db.Column(db.Float)
    total = db.Column(db.Float)

    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id_cliente'))


class DetallePedido(db.Model):
    id_pedido = db.Column(db.Integer, db.ForeignKey('pedido.id_pedido'), primary_key=True)
    id_producto = db.Column(db.Integer, db.ForeignKey('producto.id_producto'), primary_key=True)
    cantidad = db.Column(db.Integer)
    precio_unitario = db.Column(db.Float)
    subtotal = db.Column(db.Float)


class Pago(db.Model):
    id_pago = db.Column(db.Integer, primary_key=True)
    metodo_pago = db.Column(db.String(50))
    fecha_pago = db.Column(db.DateTime, default=datetime.utcnow)
    monto = db.Column(db.Float)
    estado_pago = db.Column(db.String(50))

    id_pedido = db.Column(db.Integer, db.ForeignKey('pedido.id_pedido'))


class Envio(db.Model):
    id_envio = db.Column(db.Integer, primary_key=True)
    metodo_envio = db.Column(db.String(50))
    tracking = db.Column(db.String(100))
    fecha_entrega = db.Column(db.DateTime)
    estado_envio = db.Column(db.String(50))

    id_pedido = db.Column(db.Integer, db.ForeignKey('pedido.id_pedido'))


class Direccion(db.Model):
    id_direccion = db.Column(db.Integer, primary_key=True)
    provincia = db.Column(db.String(100))
    ciudad = db.Column(db.String(100))
    calle_principal = db.Column(db.String(100))
    calle_secundaria = db.Column(db.String(100))

    id_cliente = db.Column(db.Integer, db.ForeignKey('cliente.id_cliente'))


class Repartidor(db.Model):
    id_repartidor = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    telefono = db.Column(db.String(20))