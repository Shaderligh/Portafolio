import tkinter as tk
import random

CELDA = 25            
COLUMNAS = 24
FILAS = 20
ANCHO = CELDA * COLUMNAS
ALTO = CELDA * FILAS
VELOCIDAD_INICIAL = 140   
VELOCIDAD_MINIMA = 60

COLOR_FONDO = "#1e1e2e"
COLOR_CUADRICULA = "#262637"
COLOR_CABEZA = "#a6e3a1"
COLOR_CUERPO = "#74c69d"
COLOR_COMIDA = "#f38ba8"
COLOR_TEXTO = "#cdd6f4"


class Culebrita:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("🐍 La Culebrita")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg=COLOR_FONDO)

        self.record = 0
        self.barra = tk.Frame(ventana, bg=COLOR_FONDO)
        self.barra.pack(fill="x", padx=10, pady=(8, 0))

        self.etiqueta_puntos = tk.Label(
            self.barra, text="Puntos: 0", font=("Arial", 14, "bold"),
            bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.etiqueta_puntos.pack(side="left")

        self.etiqueta_record = tk.Label(
            self.barra, text="Récord: 0", font=("Arial", 14, "bold"),
            bg=COLOR_FONDO, fg=COLOR_TEXTO)
        self.etiqueta_record.pack(side="right")

        self.lienzo = tk.Canvas(
            ventana, width=ANCHO, height=ALTO, bg=COLOR_FONDO,
            highlightthickness=0)
        self.lienzo.pack(padx=10, pady=10)

        
        ventana.bind("<Up>", lambda e: self.cambiar_direccion("arriba"))
        ventana.bind("<Down>", lambda e: self.cambiar_direccion("abajo"))
        ventana.bind("<Left>", lambda e: self.cambiar_direccion("izquierda"))
        ventana.bind("<Right>", lambda e: self.cambiar_direccion("derecha"))
        ventana.bind("<w>", lambda e: self.cambiar_direccion("arriba"))
        ventana.bind("<s>", lambda e: self.cambiar_direccion("abajo"))
        ventana.bind("<a>", lambda e: self.cambiar_direccion("izquierda"))
        ventana.bind("<d>", lambda e: self.cambiar_direccion("derecha"))
        ventana.bind("<space>", self.pausar)
        ventana.bind("<Return>", self.reiniciar)
        ventana.bind("<r>", self.reiniciar)

        self.mostrar_inicio()

    
    def mostrar_inicio(self):
        self.en_juego = False
        self.pausado = False
        self.dibujar_fondo()
        self.lienzo.create_text(
            ANCHO // 2, ALTO // 2 - 30, text="🐍 LA CULEBRITA",
            font=("Arial", 30, "bold"), fill=COLOR_CABEZA)
        self.lienzo.create_text(
            ANCHO // 2, ALTO // 2 + 20,
            text="Flechas o WASD para moverte\nEspacio = pausa",
            font=("Arial", 14), fill=COLOR_TEXTO, justify="center")
        self.lienzo.create_text(
            ANCHO // 2, ALTO // 2 + 80, text="Presiona ENTER para jugar",
            font=("Arial", 16, "bold"), fill=COLOR_COMIDA)

    def reiniciar(self, evento=None):
        if self.en_juego and not self.pausado:
            return
        self.serpiente = [(COLUMNAS // 2, FILAS // 2),
                          (COLUMNAS // 2 - 1, FILAS // 2),
                          (COLUMNAS // 2 - 2, FILAS // 2)]
        self.direccion = "derecha"
        self.proxima_direccion = "derecha"
        self.puntos = 0
        self.velocidad = VELOCIDAD_INICIAL
        self.en_juego = True
        self.pausado = False
        self.actualizar_puntos()
        self.colocar_comida()
        self.bucle()

    def pausar(self, evento=None):
        if not self.en_juego:
            return
        self.pausado = not self.pausado
        if self.pausado:
            self.dibujar()
            self.lienzo.create_text(
                ANCHO // 2, ALTO // 2, text="PAUSA",
                font=("Arial", 32, "bold"), fill=COLOR_TEXTO)
        else:
            self.bucle()

    def fin_del_juego(self):
        self.en_juego = False
        if self.puntos > self.record:
            self.record = self.puntos
            self.etiqueta_record.config(text=f"Récord: {self.record}")
        self.lienzo.create_rectangle(
            ANCHO // 2 - 190, ALTO // 2 - 70, ANCHO // 2 + 190, ALTO // 2 + 70,
            fill=COLOR_FONDO, outline=COLOR_COMIDA, width=3)
        self.lienzo.create_text(
            ANCHO // 2, ALTO // 2 - 30, text="¡Game Over!",
            font=("Arial", 28, "bold"), fill=COLOR_COMIDA)
        self.lienzo.create_text(
            ANCHO // 2, ALTO // 2 + 10, text=f"Puntos: {self.puntos}",
            font=("Arial", 16), fill=COLOR_TEXTO)
        self.lienzo.create_text(
            ANCHO // 2, ALTO // 2 + 40, text="ENTER para jugar de nuevo",
            font=("Arial", 13), fill=COLOR_TEXTO)

    
    def cambiar_direccion(self, nueva):
        opuestas = {"arriba": "abajo", "abajo": "arriba",
                    "izquierda": "derecha", "derecha": "izquierda"}
        
        if nueva != opuestas[self.direccion]:
            self.proxima_direccion = nueva

    def colocar_comida(self):
        libres = [(x, y) for x in range(COLUMNAS) for y in range(FILAS)
                  if (x, y) not in self.serpiente]
        self.comida = random.choice(libres) if libres else None

    def actualizar_puntos(self):
        self.etiqueta_puntos.config(text=f"Puntos: {self.puntos}")

    def bucle(self):
        if not self.en_juego or self.pausado:
            return

        self.direccion = self.proxima_direccion
        x, y = self.serpiente[0]
        if self.direccion == "arriba":
            y -= 1
        elif self.direccion == "abajo":
            y += 1
        elif self.direccion == "izquierda":
            x -= 1
        else:
            x += 1
        cabeza = (x, y)

        if (x < 0 or x >= COLUMNAS or y < 0 or y >= FILAS
                or cabeza in self.serpiente[:-1]):
            self.dibujar()
            self.fin_del_juego()
            return

        self.serpiente.insert(0, cabeza)

        if cabeza == self.comida:
            self.puntos += 10
            self.actualizar_puntos()
            self.colocar_comida()
            # Cada comida la hace un poquito más rápida
            self.velocidad = max(VELOCIDAD_MINIMA, self.velocidad - 4)
        else:
            self.serpiente.pop()

        self.dibujar()
        self.ventana.after(self.velocidad, self.bucle)

    def dibujar_fondo(self):
        self.lienzo.delete("all")
        for i in range(COLUMNAS + 1):
            self.lienzo.create_line(i * CELDA, 0, i * CELDA, ALTO,
                                    fill=COLOR_CUADRICULA)
        for j in range(FILAS + 1):
            self.lienzo.create_line(0, j * CELDA, ANCHO, j * CELDA,
                                    fill=COLOR_CUADRICULA)

    def dibujar(self):
        self.dibujar_fondo()

      
        if self.comida:
            cx, cy = self.comida
            self.lienzo.create_oval(
                cx * CELDA + 3, cy * CELDA + 3,
                (cx + 1) * CELDA - 3, (cy + 1) * CELDA - 3,
                fill=COLOR_COMIDA, outline="")

     
        for i, (sx, sy) in enumerate(self.serpiente):
            color = COLOR_CABEZA if i == 0 else COLOR_CUERPO
            self.lienzo.create_rectangle(
                sx * CELDA + 1, sy * CELDA + 1,
                (sx + 1) * CELDA - 1, (sy + 1) * CELDA - 1,
                fill=color, outline="")

        hx, hy = self.serpiente[0]
        px, py = hx * CELDA, hy * CELDA
        ojos = {
            "derecha":   [(CELDA - 9, 6), (CELDA - 9, CELDA - 10)],
            "izquierda": [(5, 6), (5, CELDA - 10)],
            "arriba":    [(6, 5), (CELDA - 10, 5)],
            "abajo":     [(6, CELDA - 9), (CELDA - 10, CELDA - 9)],
        }[self.direccion]
        for ox, oy in ojos:
            self.lienzo.create_oval(px + ox, py + oy, px + ox + 4, py + oy + 4,
                                    fill=COLOR_FONDO, outline="")


if __name__ == "__main__":
    ventana = tk.Tk()
    Culebrita(ventana)
    ventana.mainloop()
