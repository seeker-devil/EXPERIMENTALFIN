from app import app
from models import db, Categoria, Producto

with app.app_context():
    # Crear categorías
    cat1 = Categoria(nombre_categoria="Chocolate")
    cat2 = Categoria(nombre_categoria="Vino")

    db.session.add_all([cat1, cat2])
    db.session.commit()

    # Crear productos
    p1 = Producto(
        nombre="Chocolate 70% Cacao",
        descripcion="Intenso, notas tostadas y final elegante.",
        precio=4.50,
        requiere_mayoria_edad=False,
        id_categoria=cat1.id_categoria
    )

    p2 = Producto(
        nombre="Trufas Artesanales",
        descripcion="Cremosas y delicadas, perfectas para regalo.",
        precio=6.25,
        requiere_mayoria_edad=False,
        id_categoria=cat1.id_categoria
    )

    p3 = Producto(
        nombre="Vino Tinto Reserva",
        descripcion="Cuerpo medio, ideal para maridar con cacao.",
        precio=12.90,
        requiere_mayoria_edad=True,
        id_categoria=cat2.id_categoria
    )

    db.session.add_all([p1, p2, p3])
    db.session.commit()

    print("Datos insertados correctamente 🚀")