"""Carga datos de ejemplo en smartstock.db para demostrar el sistema.

Uso:  py datos_ejemplo.py
ATENCIÓN: borra los productos, ventas y entradas que existan.
"""
import random
from datetime import datetime, timedelta

from database import conexion, inicializar

PRODUCTOS = [
    # codigo, nombre, categoria, precio, stock inicial, stock minimo
    ("P001", "Arroz 1 lb", "Granos básicos", 0.95, 120, 30),
    ("P002", "Frijol rojo 1 lb", "Granos básicos", 1.25, 90, 25),
    ("P003", "Azúcar 2 lb", "Abarrotes", 1.60, 70, 20),
    ("P004", "Aceite 750 ml", "Abarrotes", 2.85, 45, 15),
    ("P005", "Leche entera 1 L", "Lácteos", 1.35, 60, 20),
    ("P006", "Huevos (cartón 15)", "Lácteos", 3.75, 35, 10),
    ("P007", "Café molido 200 g", "Bebidas", 3.10, 30, 10),
    ("P008", "Agua 600 ml", "Bebidas", 0.50, 150, 40),
    ("P009", "Gaseosa 2 L", "Bebidas", 2.00, 50, 15),
    ("P010", "Jabón de baño", "Higiene", 0.80, 40, 12),
    ("P011", "Papel higiénico 4 u.", "Higiene", 2.40, 25, 10),
    ("P012", "Detergente 1 kg", "Limpieza", 3.40, 18, 8),
    ("P013", "Pan molde", "Panadería", 2.25, 20, 8),
    ("P014", "Sal 1 lb", "Abarrotes", 0.45, 12, 10),
]

PROVEEDORES = ["Distribuidora La Central", "Abarrotes El Sol",
               "Lácteos del Valle", "Bebidas Express"]

# Peso de cada producto al simular ventas (los más altos se venden más)
POPULARIDAD = [9, 7, 5, 4, 8, 4, 3, 10, 6, 2, 3, 2, 5, 1]


def limpiar_tablas(conn):
    for tabla in ("detalle_venta", "ventas", "entradas", "productos"):
        conn.execute(f"DELETE FROM {tabla}")
    conn.execute("DELETE FROM sqlite_sequence")


def cargar():
    random.seed(7)
    inicializar()
    hoy = datetime.now().replace(hour=8, minute=0, second=0, microsecond=0)
    inicio = hoy - timedelta(days=20)

    with conexion() as conn:
        limpiar_tablas(conn)
        ids = []
        for codigo, nombre, categoria, precio, stock, minimo in PRODUCTOS:
            cursor = conn.execute("""
                INSERT INTO productos
                (codigo, nombre, categoria, precio, stock, stock_minimo)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (codigo, nombre, categoria, precio, stock, minimo))
            ids.append(cursor.lastrowid)

        for dia in range(21):
            fecha_dia = inicio + timedelta(days=dia)

            # Una entrada de mercadería cada 5 días
            if dia % 5 == 0:
                producto_id = random.choice(ids[:9])
                cantidad = random.randint(20, 40)
                conn.execute("""
                    INSERT INTO entradas (fecha, producto_id, cantidad, proveedor, nota)
                    VALUES (?, ?, ?, ?, ?)
                """, (fecha_dia.strftime("%Y-%m-%d %H:%M:%S"), producto_id,
                      cantidad, random.choice(PROVEEDORES), "Reabastecimiento"))
                conn.execute("UPDATE productos SET stock = stock + ? WHERE id = ?",
                             (cantidad, producto_id))

            for _ in range(random.randint(2, 5)):
                hora = fecha_dia + timedelta(minutes=random.randint(0, 600))
                elegidos = set(random.choices(ids, weights=POPULARIDAD,
                                              k=random.randint(1, 4)))
                lineas = []
                for producto_id in elegidos:
                    precio, stock, minimo = conn.execute(
                        "SELECT precio, stock, stock_minimo FROM productos WHERE id = ?",
                        (producto_id,)).fetchone()
                    cantidad = min(random.randint(1, 4), stock)
                    if cantidad > 0:
                        lineas.append((producto_id, cantidad, precio))
                if not lineas:
                    continue

                total = round(sum(c * p for _, c, p in lineas), 2)
                venta_id = conn.execute(
                    "INSERT INTO ventas (fecha, total) VALUES (?, ?)",
                    (hora.strftime("%Y-%m-%d %H:%M:%S"), total)).lastrowid
                for producto_id, cantidad, precio in lineas:
                    conn.execute("""
                        INSERT INTO detalle_venta
                        (venta_id, producto_id, cantidad, precio_unitario)
                        VALUES (?, ?, ?, ?)
                    """, (venta_id, producto_id, cantidad, precio))
                    conn.execute("UPDATE productos SET stock = stock - ? WHERE id = ?",
                                 (cantidad, producto_id))

    print("Datos de ejemplo cargados en smartstock.db")


if __name__ == "__main__":
    cargar()
