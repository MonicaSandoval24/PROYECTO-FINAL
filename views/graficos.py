from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

AZUL = "#2563EB"
VERDE = "#16A34A"
TEXTO = "#334155"
GRIS = "#94A3B8"


def crear_lienzo(parent):
    figura = Figure(figsize=(5, 3.4), dpi=100)
    figura.patch.set_facecolor("white")
    lienzo = FigureCanvasTkAgg(figura, master=parent)
    lienzo.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=(0, 10))
    return figura, lienzo


def _preparar_ejes(figura, titulo):
    figura.clear()
    ejes = figura.add_subplot(111)
    ejes.set_title(titulo, fontsize=11, color=TEXTO, loc="left", pad=10)
    for lado in ("top", "right"):
        ejes.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ejes.spines[lado].set_color(GRIS)
    ejes.tick_params(colors=TEXTO, labelsize=8)
    return ejes


def _sin_datos(ejes, lienzo):
    ejes.text(0.5, 0.5, "Todavía no hay ventas registradas",
              ha="center", va="center", color=GRIS, fontsize=10,
              transform=ejes.transAxes)
    ejes.set_xticks([])
    ejes.set_yticks([])
    lienzo.draw()


def dibujar_mas_vendidos(figura, lienzo, datos):
    ejes = _preparar_ejes(figura, "Productos más vendidos (unidades)")
    if not datos:
        _sin_datos(ejes, lienzo)
        return

    # Se invierte para que el más vendido quede arriba en barras horizontales
    nombres = [fila[0] for fila in datos][::-1]
    unidades = [fila[1] for fila in datos][::-1]

    barras = ejes.barh(nombres, unidades, color=AZUL, height=0.6)
    ejes.bar_label(barras, padding=3, fontsize=8, color=TEXTO)
    ejes.set_xlabel("Unidades vendidas", fontsize=9, color=TEXTO)
    ejes.margins(x=0.15)
    figura.tight_layout()
    lienzo.draw()


def dibujar_ingresos(figura, lienzo, datos, periodo):
    ejes = _preparar_ejes(figura, f"Ingresos por {periodo.lower()} ($)")
    if not datos:
        _sin_datos(ejes, lienzo)
        return

    etiquetas = [fila[0] for fila in datos]
    montos = [fila[1] for fila in datos]

    ejes.plot(etiquetas, montos, color=VERDE, marker="o", linewidth=2)
    ejes.fill_between(etiquetas, montos, color=VERDE, alpha=0.12)
    ejes.set_ylabel("Ingresos ($)", fontsize=9, color=TEXTO)
    ejes.set_ylim(bottom=0)
    ejes.grid(axis="y", color="#E2E8F0")
    figura.autofmt_xdate(rotation=35)
    figura.tight_layout()
    lienzo.draw()
