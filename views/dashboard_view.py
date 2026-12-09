import customtkinter as ctk

from models.reportes import (PERIODOS, ingresos_por_periodo,
                             productos_mas_vendidos, resumen_ventas)
from views.graficos import crear_lienzo, dibujar_ingresos, dibujar_mas_vendidos


class DashboardWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Dashboard de ventas")
        self.geometry("1100x720")
        self.minsize(900, 620)
        self.configure(fg_color="#F1F5F9")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.crear_interfaz()
        self.recargar()
        self.after(100, self.lift)
        self.after(150, self.focus_force)

    def crear_interfaz(self):
        encabezado = ctk.CTkFrame(self, fg_color="transparent")
        encabezado.grid(row=0, column=0, sticky="ew", padx=28, pady=(20, 6))

        ctk.CTkLabel(encabezado, text="Dashboard de ventas",
                     font=("Arial", 24, "bold"),
                     text_color="#0F172A").pack(side="left")

        ctk.CTkButton(encabezado, text="Actualizar", width=105,
                      command=self.recargar).pack(side="right", padx=4)
        self.periodo_var = ctk.StringVar(value="Día")
        ctk.CTkOptionMenu(encabezado, values=list(PERIODOS),
                          variable=self.periodo_var, width=110,
                          command=lambda valor: self.recargar()).pack(
                              side="right", padx=4)
        ctk.CTkLabel(encabezado, text="Agrupar ingresos por:",
                     font=("Arial", 12), text_color="#475569").pack(
                         side="right", padx=6)

        tarjetas = ctk.CTkFrame(self, fg_color="transparent")
        tarjetas.grid(row=1, column=0, sticky="ew", padx=22, pady=8)
        for col in range(4):
            tarjetas.grid_columnconfigure(col, weight=1)

        self.valores = {}
        for col, (clave, titulo) in enumerate([
            ("ventas", "Ventas realizadas"),
            ("ingresos", "Ingresos totales"),
            ("unidades", "Unidades vendidas"),
            ("ticket_promedio", "Venta promedio"),
        ]):
            self.valores[clave] = self.crear_tarjeta(tarjetas, col, titulo)

        graficos = ctk.CTkFrame(self, fg_color="transparent")
        graficos.grid(row=2, column=0, sticky="nsew", padx=22, pady=(8, 20))
        graficos.grid_columnconfigure((0, 1), weight=1)
        graficos.grid_rowconfigure(0, weight=1)

        self.fig_top, self.lienzo_top = crear_lienzo(
            self.crear_panel(graficos, 0))
        self.fig_ingresos, self.lienzo_ingresos = crear_lienzo(
            self.crear_panel(graficos, 1))

    def crear_tarjeta(self, parent, column, titulo):
        tarjeta = ctk.CTkFrame(parent, fg_color="white", corner_radius=12)
        tarjeta.grid(row=0, column=column, sticky="ew", padx=6, pady=4)
        ctk.CTkLabel(tarjeta, text=titulo, font=("Arial", 11),
                     text_color="#64748B").pack(anchor="w", padx=15, pady=(12, 2))
        valor = ctk.CTkLabel(tarjeta, text="0", font=("Arial", 24, "bold"),
                             text_color="#0F172A")
        valor.pack(anchor="w", padx=15, pady=(0, 12))
        return valor

    def crear_panel(self, parent, column):
        panel = ctk.CTkFrame(parent, fg_color="white", corner_radius=12)
        panel.grid(row=0, column=column, sticky="nsew", padx=6)
        ctk.CTkFrame(panel, fg_color="transparent", height=10).pack()
        return panel

    def recargar(self):
        resumen = resumen_ventas()
        self.valores["ventas"].configure(text=str(resumen["ventas"]))
        self.valores["ingresos"].configure(text=f"${resumen['ingresos']:.2f}")
        self.valores["unidades"].configure(text=str(resumen["unidades"]))
        self.valores["ticket_promedio"].configure(
            text=f"${resumen['ticket_promedio']:.2f}")

        periodo = self.periodo_var.get()
        dibujar_mas_vendidos(self.fig_top, self.lienzo_top,
                             productos_mas_vendidos())
        dibujar_ingresos(self.fig_ingresos, self.lienzo_ingresos,
                         ingresos_por_periodo(periodo), periodo)
