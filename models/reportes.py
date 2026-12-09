from database import conexion

# Cantidad de caracteres de la fecha "AAAA-MM-DD HH:MM:SS" que se toman
# para agrupar: 10 -> "AAAA-MM-DD" (por día), 7 -> "AAAA-MM" (por mes).
PERIODOS = {
    "Día": 10,
    "Mes": 7,
}


def resumen_ventas():
    with conexion() as conn:
        cantidad, total = conn.execute(
            "SELECT COUNT(*), COALESCE(SUM(total), 0) FROM ventas"
        ).fetchone()
        unidades = conn.execute(
            "SELECT COALESCE(SUM(cantidad), 0) FROM detalle_venta"
        ).fetchone()[0]

    promedio = total / cantidad if cantidad else 0
    return {
        "ventas": cantidad,
        "ingresos": round(total, 2),
        "unidades": unidades,
        "ticket_promedio": round(promedio, 2),
    }


def productos_mas_vendidos(limite=5):
    with conexion() as conn:
        return conn.execute("""
            SELECT p.nombre,
                   SUM(d.cantidad) AS unidades,
                   SUM(d.cantidad * d.precio_unitario) AS ingresos
            FROM detalle_venta d
            JOIN productos p ON p.id = d.producto_id
            GROUP BY p.id
            ORDER BY unidades DESC, ingresos DESC
            LIMIT ?
        """, (limite,)).fetchall()


def ingresos_por_periodo(periodo="Día", limite=15):
    largo = PERIODOS[periodo]
    with conexion() as conn:
        filas = conn.execute("""
            SELECT substr(fecha, 1, ?) AS etiqueta, SUM(total)
            FROM ventas
            GROUP BY etiqueta
            ORDER BY etiqueta DESC
            LIMIT ?
        """, (largo, limite)).fetchall()
    return list(reversed(filas))
