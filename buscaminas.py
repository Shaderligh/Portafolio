import math
import random
import tkinter as tk

NIVELES = {"Fácil": (9, 9, 10), "Medio": (14, 14, 35), "Difícil": (20, 16, 60)}
TAM = 34

FONDO = "#fff1e6"
MARCO = "#ffd6e0"
OCULTA = "#ffc8dd"
OCULTA_SOMBRA = "#f2a1c0"
OCULTA_BRILLO = "#ffe3ee"
ABIERTA = "#fffaf3"
ABIERTA_BORDE = "#f1dccb"
EXPLOTADA = "#ff9aa2"
TEXTO = "#7a4b63"
FLOR = "#ff6b9d"
CENTRO_FLOR = "#ffd166"
MINA = "#6d597a"
SELECCIONADO = "#ffadc6"
NORMAL = "#ffe5ec"
COLORES = {1: "#4d9de0", 2: "#59b36b", 3: "#ef6f6c", 4: "#9b5de5",
           5: "#e07a5f", 6: "#2ec4b6", 7: "#6d597a", 8: "#8d99ae"}


class BuscaminasPastel:
    def __init__(self, root):
        self.root = root
        root.title("Buscaminas Pastel")
        root.configure(bg=FONDO)
        root.resizable(False, False)

        self.nivel = "Fácil"
        self.id_tiempo = None

        fila_niveles = tk.Frame(root, bg=FONDO)
        fila_niveles.pack(pady=(14, 8))
        self.botones_nivel = {}
        for nombre in NIVELES:
            boton = tk.Label(fila_niveles, text=nombre, font=("Segoe UI", 11, "bold"),
                             fg=TEXTO, padx=16, pady=5, cursor="hand2")
            boton.pack(side="left", padx=4)
            boton.bind("<Button-1>", lambda e, n=nombre: self.cambiar_nivel(n))
            self.botones_nivel[nombre] = boton

        cabecera = tk.Frame(root, bg=MARCO, padx=14, pady=10)
        cabecera.pack(padx=14, fill="x")
        self.lbl_flores = self.contador(cabecera, "FLORES", "left", FLOR)
        self.lbl_tiempo = self.contador(cabecera, "TIEMPO", "right", "#4d9de0")
        self.cara = tk.Canvas(cabecera, width=52, height=52, bg=MARCO,
                              highlightthickness=0, cursor="hand2")
        self.cara.pack(side="left", expand=True)
        self.cara.bind("<Button-1>", lambda e: self.nuevo_juego())

        self.tablero = tk.Canvas(root, bg=FONDO, highlightthickness=0)
        self.tablero.pack(padx=14, pady=10)
        self.tablero.bind("<Button-1>", self.clic_izquierdo)
        self.tablero.bind("<Button-2>", self.clic_derecho)
        self.tablero.bind("<Button-3>", self.clic_derecho)

        self.mensaje = tk.Label(root, font=("Segoe UI", 10), bg=FONDO, fg=TEXTO)
        self.mensaje.pack(pady=(0, 14))

        self.nuevo_juego()

    def contador(self, padre, titulo, lado, color):
        marco = tk.Frame(padre, bg=MARCO)
        marco.pack(side=lado)
        tk.Label(marco, text=titulo, font=("Segoe UI", 8, "bold"),
                 bg=MARCO, fg=TEXTO).pack()
        numero = tk.Label(marco, text="000", font=("Consolas", 20, "bold"),
                          bg=ABIERTA, fg=color, padx=10, pady=2)
        numero.pack()
        return numero

    def cambiar_nivel(self, nombre):
        self.nivel = nombre
        self.nuevo_juego()

    def nuevo_juego(self):
        if self.id_tiempo:
            self.root.after_cancel(self.id_tiempo)
            self.id_tiempo = None

        self.cols, self.filas, self.total_minas = NIVELES[self.nivel]
        self.tablero.config(width=self.cols * TAM, height=self.filas * TAM)
        self.minas = set()
        self.numeros = [[0] * self.cols for _ in range(self.filas)]
        self.abierta = [[False] * self.cols for _ in range(self.filas)]
        self.bandera = [[False] * self.cols for _ in range(self.filas)]
        self.banderas = 0
        self.seguras = self.cols * self.filas - self.total_minas
        self.estado = "listo"
        self.explotada = None
        self.tiempo = 0

        for nombre, boton in self.botones_nivel.items():
            boton.config(bg=SELECCIONADO if nombre == self.nivel else NORMAL)

        self.actualizar_contadores()
        self.dibujar_todo()
        self.dibujar_cara()
        self.mensaje.config(text="Clic izquierdo abre  ·  Clic derecho pone una flor")

    def actualizar_contadores(self):
        self.lbl_flores.config(text=f"{self.total_minas - self.banderas:03d}")
        self.lbl_tiempo.config(text=f"{self.tiempo:03d}")

    def vecinos(self, x, y):
        resultado = []
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                a, b = x + dx, y + dy
                if (dx or dy) and 0 <= a < self.cols and 0 <= b < self.filas:
                    resultado.append((a, b))
        return resultado

    def colocar_minas(self, sx, sy):
        prohibidas = {(sx, sy), *self.vecinos(sx, sy)}
        candidatas = [(x, y) for y in range(self.filas) for x in range(self.cols)
                      if (x, y) not in prohibidas]
        self.minas = set(random.sample(candidatas, self.total_minas))
        for x, y in self.minas:
            for a, b in self.vecinos(x, y):
                self.numeros[b][a] += 1

    def tic(self):
        if self.estado != "jugando":
            return
        self.tiempo = min(999, self.tiempo + 1)
        self.lbl_tiempo.config(text=f"{self.tiempo:03d}")
        self.id_tiempo = self.root.after(1000, self.tic)

    def celda(self, evento):
        x, y = evento.x // TAM, evento.y // TAM
        if 0 <= x < self.cols and 0 <= y < self.filas:
            return x, y
        return None

    def clic_izquierdo(self, evento):
        pos = self.celda(evento)
        if not pos or self.estado in ("ganado", "perdido"):
            return
        x, y = pos
        if self.bandera[y][x]:
            return

        if self.estado == "listo":
            self.colocar_minas(x, y)
            self.estado = "jugando"
            self.id_tiempo = self.root.after(1000, self.tic)

        if self.abierta[y][x]:
            self.abrir_alrededor(x, y)
        elif (x, y) in self.minas:
            self.perder(x, y)
            return
        else:
            self.abrir(x, y)

        if self.estado == "jugando" and self.seguras == 0:
            self.ganar()

    def clic_derecho(self, evento):
        pos = self.celda(evento)
        if not pos or self.estado in ("ganado", "perdido"):
            return
        x, y = pos
        if self.abierta[y][x]:
            return
        self.bandera[y][x] = not self.bandera[y][x]
        self.banderas += 1 if self.bandera[y][x] else -1
        self.actualizar_contadores()
        self.dibujar_celda(x, y)

    def abrir(self, x, y):
        pila = [(x, y)]
        while pila:
            a, b = pila.pop()
            if self.abierta[b][a] or self.bandera[b][a]:
                continue
            self.abierta[b][a] = True
            self.seguras -= 1
            self.dibujar_celda(a, b)
            if self.numeros[b][a] == 0:
                pila.extend(self.vecinos(a, b))

    def abrir_alrededor(self, x, y):
        n = self.numeros[y][x]
        if n == 0:
            return
        vecinos = self.vecinos(x, y)
        if sum(self.bandera[b][a] for a, b in vecinos) != n:
            return
        for a, b in vecinos:
            if not self.bandera[b][a] and not self.abierta[b][a]:
                if (a, b) in self.minas:
                    self.perder(a, b)
                    return
                self.abrir(a, b)

    def perder(self, x, y):
        self.estado = "perdido"
        self.explotada = (x, y)
        self.dibujar_todo()
        self.dibujar_cara()
        self.mensaje.config(text="¡Boom! Toca la carita para intentarlo otra vez")

    def ganar(self):
        self.estado = "ganado"
        for x, y in self.minas:
            self.bandera[y][x] = True
        self.banderas = self.total_minas
        self.actualizar_contadores()
        self.dibujar_todo()
        self.dibujar_cara()
        self.mensaje.config(text=f"¡Ganaste en {self.tiempo} segundos!")

    def rect(self, x1, y1, x2, y2, r, **opciones):
        puntos = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
                  x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
                  x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
        return self.tablero.create_polygon(puntos, smooth=True, **opciones)

    def dibujar_todo(self):
        self.tablero.delete("all")
        for y in range(self.filas):
            for x in range(self.cols):
                self.dibujar_celda(x, y)

    def dibujar_celda(self, x, y):
        t = self.tablero
        etiqueta = f"c{x}_{y}"
        t.delete(etiqueta)
        x1, y1 = x * TAM, y * TAM
        x2, y2 = x1 + TAM, y1 + TAM
        cx, cy = x1 + TAM / 2, y1 + TAM / 2
        es_mina = (x, y) in self.minas
        perdido = self.estado == "perdido"

        if self.abierta[y][x] or (perdido and es_mina and not self.bandera[y][x]):
            color = EXPLOTADA if self.explotada == (x, y) else ABIERTA
            self.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, 6, fill=color,
                      outline=ABIERTA_BORDE, width=2, tags=etiqueta)
            if es_mina:
                self.dibujar_mina(cx, cy, etiqueta)
            elif self.numeros[y][x]:
                n = self.numeros[y][x]
                t.create_text(cx, cy, text=str(n), fill=COLORES[n],
                              font=("Segoe UI", 15, "bold"), tags=etiqueta)
        else:
            self.rect(x1 + 2, y1 + 4, x2 - 2, y2 - 1, 8, fill=OCULTA_SOMBRA,
                      outline="", tags=etiqueta)
            self.rect(x1 + 2, y1 + 2, x2 - 2, y2 - 4, 8, fill=OCULTA,
                      outline="", tags=etiqueta)
            t.create_line(x1 + 9, y1 + 7, x1 + 17, y1 + 7, fill=OCULTA_BRILLO,
                          width=3, capstyle="round", tags=etiqueta)
            if self.bandera[y][x]:
                self.dibujar_flor(cx, cy - 1, etiqueta)
                if perdido and not es_mina:
                    t.create_line(cx - 9, cy - 9, cx + 9, cy + 7, fill="#d62839",
                                  width=3, capstyle="round", tags=etiqueta)
                    t.create_line(cx + 9, cy - 9, cx - 9, cy + 7, fill="#d62839",
                                  width=3, capstyle="round", tags=etiqueta)

    def dibujar_mina(self, cx, cy, etiqueta):
        t = self.tablero
        for i in range(8):
            ang = i * math.pi / 4
            t.create_line(cx, cy, cx + 11 * math.cos(ang), cy + 11 * math.sin(ang),
                          fill=MINA, width=3, capstyle="round", tags=etiqueta)
        t.create_oval(cx - 8, cy - 8, cx + 8, cy + 8, fill=MINA, outline="", tags=etiqueta)
        t.create_oval(cx - 4, cy - 5, cx - 1, cy - 2, fill="white", outline="", tags=etiqueta)

    def dibujar_flor(self, cx, cy, etiqueta):
        t = self.tablero
        for i in range(5):
            ang = -math.pi / 2 + i * 2 * math.pi / 5
            px, py = cx + 6 * math.cos(ang), cy + 6 * math.sin(ang)
            t.create_oval(px - 5, py - 5, px + 5, py + 5, fill=FLOR,
                          outline="#e8528a", tags=etiqueta)
        t.create_oval(cx - 4, cy - 4, cx + 4, cy + 4, fill=CENTRO_FLOR,
                      outline="#f4b942", tags=etiqueta)

    def dibujar_cara(self):
        c = self.cara
        c.delete("all")
        c.create_oval(4, 4, 48, 48, fill="#ffe08a", outline="#f4b942", width=3)
        c.create_oval(8, 28, 17, 35, fill="#ffadc6", outline="")
        c.create_oval(35, 28, 44, 35, fill="#ffadc6", outline="")

        if self.estado == "perdido":
            for ex in (19, 33):
                c.create_line(ex - 4, 16, ex + 4, 24, fill=TEXTO, width=3, capstyle="round")
                c.create_line(ex + 4, 16, ex - 4, 24, fill=TEXTO, width=3, capstyle="round")
            c.create_arc(18, 33, 34, 46, start=0, extent=180, style="arc",
                         outline=TEXTO, width=3)
        elif self.estado == "ganado":
            for ex in (19, 33):
                c.create_arc(ex - 5, 15, ex + 5, 27, start=0, extent=180, style="arc",
                             outline=TEXTO, width=3)
            c.create_arc(15, 24, 37, 42, start=180, extent=180, style="chord",
                         fill=TEXTO, outline=TEXTO)
        else:
            c.create_oval(16, 17, 22, 23, fill=TEXTO, outline="")
            c.create_oval(30, 17, 36, 23, fill=TEXTO, outline="")
            c.create_arc(17, 26, 35, 40, start=180, extent=180, style="arc",
                         outline=TEXTO, width=3)


if __name__ == "__main__":
    ventana = tk.Tk()
    BuscaminasPastel(ventana)
    ventana.mainloop()
