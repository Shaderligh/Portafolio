import math
import random
import tkinter as tk

FONDO = "#0b0014"
CARTA = "#12002a"
ROSA = "#ff2e97"
CIAN = "#00f5ff"
AMARILLO = "#f9f871"
MORADO = "#7b2ff7"
VERDE = "#39ff14"
GRIS = "#9d8fb8"
LINEAS = "#16062a"

COLORES = [CIAN, ROSA, AMARILLO]
NIVELES = {"4 x 4": (4, 4), "6 x 4": (6, 4), "6 x 6": (6, 6)}
LADO = 68
HUECO = 9


def mezclar(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * (1 - t) + y * t):02x}" for x, y in zip(ca, cb))


def poligono(lados, giro=-90, radio=1.0, desplazo=0.0):
    return [(radio * math.cos(math.radians(giro + 360 * i / lados)),
             radio * math.sin(math.radians(giro + 360 * i / lados)) + desplazo)
            for i in range(lados)]


def estrella():
    puntos = []
    for i in range(10):
        radio = 1.0 if i % 2 == 0 else 0.45
        ang = math.radians(-90 + 36 * i)
        puntos.append((radio * math.cos(ang), radio * math.sin(ang)))
    return puntos


FORMAS = {
    "circulo": poligono(40),
    "triangulo": poligono(3, desplazo=0.25),
    "cuadrado": poligono(4, -45, 0.95),
    "rombo": poligono(4, -90, 1.1),
    "hexagono": poligono(6, 0),
    "estrella": estrella(),
}
SIMBOLOS = [(forma, color) for forma in FORMAS for color in COLORES]


class MemoriaNeon:
    def __init__(self, root):
        self.root = root
        root.title("NEON MEMORY")
        root.configure(bg=FONDO)
        root.resizable(False, False)

        self.nivel = "4 x 4"
        self.records = {}
        self.id_tiempo = None
        self.partida = 0

        tk.Label(root, text="NEON MEMORY", font=("Consolas", 26, "bold"),
                 bg=FONDO, fg=ROSA).pack(pady=(12, 0))
        tk.Frame(root, bg=CIAN, height=2).pack(fill="x", padx=60, pady=(2, 8))

        fila_niveles = tk.Frame(root, bg=FONDO)
        fila_niveles.pack()
        self.botones = {}
        for nombre in NIVELES:
            boton = self.boton(fila_niveles, nombre, lambda n=nombre: self.cambiar_nivel(n))
            boton.pack(side="left", padx=5)
            self.botones[nombre] = boton
        self.boton(fila_niveles, "NUEVO", self.nuevo_juego, AMARILLO).pack(side="left", padx=(18, 0))

        datos = tk.Frame(root, bg=FONDO)
        datos.pack(pady=8)
        self.lbl_movs = self.dato(datos, "MOVIMIENTOS", CIAN)
        self.lbl_parejas = self.dato(datos, "PAREJAS", ROSA)
        self.lbl_tiempo = self.dato(datos, "TIEMPO", AMARILLO)
        self.lbl_record = self.dato(datos, "RÉCORD", VERDE)

        self.lienzo = tk.Canvas(root, bg=FONDO, highlightthickness=2, highlightbackground=MORADO)
        self.lienzo.pack(padx=18, pady=(0, 16))
        self.lienzo.bind("<Button-1>", self.clic)
        root.bind("<Return>", lambda e: self.nuevo_juego())

        self.nuevo_juego()

    def boton(self, padre, texto, comando, color=CIAN):
        boton = tk.Label(padre, text=texto, font=("Consolas", 11, "bold"), fg=color, bg=FONDO,
                         highlightbackground=color, highlightcolor=color, highlightthickness=2,
                         padx=12, pady=3, cursor="hand2")
        boton.bind("<Button-1>", lambda e: comando())
        boton.color = color
        return boton

    def dato(self, padre, titulo, color):
        marco = tk.Frame(padre, bg=FONDO)
        marco.pack(side="left", padx=14)
        tk.Label(marco, text=titulo, font=("Consolas", 8, "bold"), bg=FONDO, fg=GRIS).pack()
        valor = tk.Label(marco, text="0", font=("Consolas", 18, "bold"), bg=FONDO, fg=color)
        valor.pack()
        return valor

    def cambiar_nivel(self, nombre):
        self.nivel = nombre
        self.nuevo_juego()

    def nuevo_juego(self):
        if self.id_tiempo:
            self.root.after_cancel(self.id_tiempo)
            self.id_tiempo = None
        self.partida += 1

        self.cols, self.filas = NIVELES[self.nivel]
        total = self.cols * self.filas
        self.pares = total // 2
        self.simbolos = random.sample(SIMBOLOS, self.pares) * 2
        random.shuffle(self.simbolos)

        self.visual = [False] * total
        self.destino = [False] * total
        self.pareja = [False] * total
        self.escala = [1.0] * total
        self.seleccion = []
        self.bloqueado = False
        self.movs = 0
        self.encontradas = 0
        self.tiempo = 0
        self.estado = "listo"

        for nombre, boton in self.botones.items():
            boton.config(bg=mezclar(boton.color, FONDO, 0.8) if nombre == self.nivel else FONDO)

        ancho = HUECO + self.cols * (LADO + HUECO)
        alto = HUECO + self.filas * (LADO + HUECO)
        self.lienzo.config(width=ancho, height=alto)
        self.lienzo.delete("all")
        for x in range(0, ancho, 24):
            self.lienzo.create_line(x, 0, x, alto, fill=LINEAS)
        for y in range(0, alto, 24):
            self.lienzo.create_line(0, y, ancho, y, fill=LINEAS)
        for i in range(total):
            self.dibujar_carta(i)

        self.actualizar_datos()

    def actualizar_datos(self):
        self.lbl_movs.config(text=str(self.movs))
        self.lbl_parejas.config(text=f"{self.encontradas}/{self.pares}")
        self.lbl_tiempo.config(text=f"{self.tiempo}s")
        record = self.records.get(self.nivel)
        self.lbl_record.config(text=f"{record[0]} mov" if record else "--")

    def tic(self):
        if self.estado != "jugando":
            return
        self.tiempo += 1
        self.lbl_tiempo.config(text=f"{self.tiempo}s")
        self.id_tiempo = self.root.after(1000, self.tic)

    def clic(self, evento):
        if self.estado == "ganado" or self.bloqueado or len(self.seleccion) >= 2:
            return
        paso = LADO + HUECO
        col = (evento.x - HUECO) // paso
        fila = (evento.y - HUECO) // paso
        if not (0 <= col < self.cols and 0 <= fila < self.filas):
            return
        if (evento.x - HUECO) % paso > LADO or (evento.y - HUECO) % paso > LADO:
            return
        i = fila * self.cols + col
        if self.destino[i] or self.pareja[i]:
            return

        if self.estado == "listo":
            self.estado = "jugando"
            self.id_tiempo = self.root.after(1000, self.tic)

        self.destino[i] = True
        self.seleccion.append(i)
        if len(self.seleccion) == 2:
            self.movs += 1
            self.lbl_movs.config(text=str(self.movs))
            self.voltear(i, True, self.comprobar)
        else:
            self.voltear(i, True)

    def comprobar(self):
        a, b = self.seleccion
        if self.simbolos[a] == self.simbolos[b]:
            self.pareja[a] = self.pareja[b] = True
            self.dibujar_carta(a)
            self.dibujar_carta(b)
            self.seleccion = []
            self.encontradas += 1
            self.lbl_parejas.config(text=f"{self.encontradas}/{self.pares}")
            if self.encontradas == self.pares:
                self.ganar()
        else:
            self.bloqueado = True
            self.root.after(650, lambda p=self.partida: self.ocultar(p))

    def ocultar(self, partida):
        if partida != self.partida:
            return
        a, b = self.seleccion
        self.destino[a] = self.destino[b] = False
        pendientes = [2]

        def listo():
            pendientes[0] -= 1
            if pendientes[0] == 0:
                self.seleccion = []
                self.bloqueado = False

        self.voltear(a, False, listo)
        self.voltear(b, False, listo)

    def voltear(self, i, arriba, despues=None):
        partida = self.partida
        paso = [0]

        def animar():
            if partida != self.partida:
                return
            paso[0] += 1
            n = paso[0]
            if n <= 6:
                self.escala[i] = 1 - n / 6
            else:
                if n == 7:
                    self.visual[i] = arriba
                self.escala[i] = (n - 6) / 6
            self.dibujar_carta(i)
            if n < 12:
                self.root.after(18, animar)
            elif despues:
                despues()

        animar()

    def ganar(self):
        self.estado = "ganado"
        if self.id_tiempo:
            self.root.after_cancel(self.id_tiempo)
            self.id_tiempo = None
        anterior = self.records.get(self.nivel)
        nuevo = anterior is None or (self.movs, self.tiempo) < anterior
        if nuevo:
            self.records[self.nivel] = (self.movs, self.tiempo)
        self.actualizar_datos()

        ancho = int(self.lienzo.cget("width"))
        alto = int(self.lienzo.cget("height"))
        cx, cy = ancho / 2, alto / 2
        mitad = min(190, ancho / 2 - 10)
        self.lienzo.create_rectangle(cx - mitad, cy - 70, cx + mitad, cy + 70,
                                     fill=FONDO, outline=ROSA, width=3, tags="final")
        self.lienzo.create_text(cx, cy - 38, text="¡COMPLETADO!", fill=ROSA,
                                font=("Consolas", 22, "bold"), tags="final")
        self.lienzo.create_text(cx, cy - 6, text=f"{self.movs} movimientos · {self.tiempo} s",
                                fill=CIAN, font=("Consolas", 12, "bold"), tags="final")
        if nuevo:
            self.lienzo.create_text(cx, cy + 18, text="¡NUEVO RÉCORD!", fill=AMARILLO,
                                    font=("Consolas", 12, "bold"), tags="final")
        self.lienzo.create_text(cx, cy + 46, text="ENTER para jugar de nuevo", fill=GRIS,
                                font=("Consolas", 10), tags="final")

    def rect(self, x1, y1, x2, y2, r, **opciones):
        r = max(1, min(r, (x2 - x1) / 2))
        puntos = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
                  x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
                  x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
        return self.lienzo.create_polygon(puntos, smooth=True, **opciones)

    def dibujar_carta(self, i):
        t = self.lienzo
        etiqueta = f"k{i}"
        t.delete(etiqueta)
        fila, col = divmod(i, self.cols)
        x1 = HUECO + col * (LADO + HUECO)
        y1 = HUECO + fila * (LADO + HUECO)
        cx, cy = x1 + LADO / 2, y1 + LADO / 2
        esc = max(self.escala[i], 0.03)
        mitad = LADO / 2 * esc
        forma, color = self.simbolos[i]

        if self.visual[i]:
            tenue = mezclar(color, FONDO, 0.6)
            relleno = mezclar(color, CARTA, 0.85) if self.pareja[i] else CARTA
            self.rect(cx - mitad, y1, cx + mitad, y1 + LADO, 10, fill=relleno,
                      outline=tenue, width=6, tags=etiqueta)
            self.rect(cx - mitad, y1, cx + mitad, y1 + LADO, 10, fill="",
                      outline=color, width=2, tags=etiqueta)
            radio = LADO * 0.28
            puntos = []
            for px, py in FORMAS[forma]:
                puntos += [cx + px * radio * esc, cy + py * radio]
            interior = mezclar(color, CARTA, 0.7) if self.pareja[i] else ""
            t.create_polygon(puntos, fill=interior, outline=tenue, width=5,
                             joinstyle="round", tags=etiqueta)
            t.create_polygon(puntos, fill="", outline=color, width=2,
                             joinstyle="round", tags=etiqueta)
        else:
            self.rect(cx - mitad, y1, cx + mitad, y1 + LADO, 10, fill=CARTA,
                      outline=MORADO, width=3, tags=etiqueta)
            for tam, tono in ((0.22, 0.0), (0.11, 0.4)):
                rombo = []
                for px, py in FORMAS["rombo"]:
                    rombo += [cx + px * LADO * tam * esc, cy + py * LADO * tam]
                t.create_polygon(rombo, fill="", outline=mezclar(MORADO, CARTA, tono),
                                 width=2, tags=etiqueta)


if __name__ == "__main__":
    ventana = tk.Tk()
    MemoriaNeon(ventana)
    ventana.mainloop()
