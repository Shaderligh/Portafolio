import random
import tkinter as tk
from datetime import date

PAPEL = "#f6f1e3"
HOJA = "#fffdf6"
TINTA = "#1f1f1f"
LAPIZ = "#2d5fa8"
ROJO = "#c0392b"
PISTA = "#2a8a6a"
GRIS = "#5a5648"
LINEA_FINA = "#9a9484"
SELECCION = "#ffe9a8"
RELACIONADA = "#f4eed8"
IGUAL = "#dbe6f7"
ERROR_FONDO = "#fde3e1"
HOVER = "#ebe4cc"

CELDA = 56
M = 3
PISTAS = {"Fácil": 40, "Medio": 32, "Difícil": 26}


def buscar(tablero, limite=2, azar=False):
    t = [fila[:] for fila in tablero]
    filas = [0] * 9
    cols = [0] * 9
    cajas = [0] * 9
    vacias = []
    for r in range(9):
        for c in range(9):
            v = t[r][c]
            if v:
                bit = 1 << v
                filas[r] |= bit
                cols[c] |= bit
                cajas[r // 3 * 3 + c // 3] |= bit
            else:
                vacias.append((r, c))
    estado = {"n": 0, "sol": None}

    def rec(k):
        if k == len(vacias):
            estado["n"] += 1
            if estado["sol"] is None:
                estado["sol"] = [f[:] for f in t]
            return estado["n"] >= limite
        mejor, menor, mascara = k, 10, 0
        for i in range(k, len(vacias)):
            r, c = vacias[i]
            libre = ~(filas[r] | cols[c] | cajas[r // 3 * 3 + c // 3]) & 0b1111111110
            n = bin(libre).count("1")
            if n < menor:
                mejor, menor, mascara = i, n, libre
                if n <= 1:
                    break
        if menor == 0:
            return False
        vacias[k], vacias[mejor] = vacias[mejor], vacias[k]
        r, c = vacias[k]
        candidatos = [v for v in range(1, 10) if mascara >> v & 1]
        if azar:
            random.shuffle(candidatos)
        caja = r // 3 * 3 + c // 3
        for v in candidatos:
            bit = 1 << v
            t[r][c] = v
            filas[r] |= bit
            cols[c] |= bit
            cajas[caja] |= bit
            termino = rec(k + 1)
            filas[r] &= ~bit
            cols[c] &= ~bit
            cajas[caja] &= ~bit
            t[r][c] = 0
            if termino:
                return True
        return False

    rec(0)
    return estado["n"], estado["sol"]


def generar(pistas):
    _, completo = buscar([[0] * 9 for _ in range(9)], 1, True)
    puzzle = [fila[:] for fila in completo]
    celdas = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(celdas)
    dadas = 81
    for r, c in celdas:
        if dadas <= pistas:
            break
        valor = puzzle[r][c]
        puzzle[r][c] = 0
        cantidad, _ = buscar(puzzle, 2)
        if cantidad == 1:
            dadas -= 1
        else:
            puzzle[r][c] = valor
    return puzzle, completo


class SudokuApp:
    def __init__(self, root):
        self.root = root
        root.title("Sudoku")
        root.configure(bg=PAPEL)
        root.resizable(False, False)

        self.nivel = "Fácil"
        self.sel = (4, 4)
        self.lapiz = False
        self.id_tiempo = None
        self.estado = "jugando"

        izquierda = tk.Frame(root, bg=PAPEL)
        izquierda.pack(side="left", padx=(22, 12), pady=22)
        tam = 9 * CELDA + 2 * M
        self.lienzo = tk.Canvas(izquierda, width=tam, height=tam, bg=HOJA, highlightthickness=0)
        self.lienzo.pack()
        self.lienzo.bind("<Button-1>", self.clic)

        derecha = tk.Frame(root, bg=PAPEL)
        derecha.pack(side="left", padx=(12, 22), pady=22, anchor="n")
        tk.Label(derecha, text="SUDOKU", font=("Georgia", 32, "bold"),
                 bg=PAPEL, fg=TINTA).pack()
        tk.Frame(derecha, bg=TINTA, height=3).pack(fill="x", pady=(0, 2))
        tk.Frame(derecha, bg=TINTA, height=1).pack(fill="x")
        tk.Label(derecha, text=f"Edición del {date.today():%d/%m/%Y}",
                 font=("Georgia", 10, "italic"), bg=PAPEL, fg=GRIS).pack(pady=(4, 12))

        niveles = tk.Frame(derecha, bg=PAPEL)
        niveles.pack()
        self.botones_nivel = {}
        for nombre in PISTAS:
            boton = self.boton(niveles, nombre, lambda n=nombre: self.cambiar_nivel(n))
            boton.pack(side="left", padx=3)
            self.botones_nivel[nombre] = boton

        self.lbl_tiempo = tk.Label(derecha, text="00:00", font=("Georgia", 24, "bold"),
                                   bg=PAPEL, fg=TINTA)
        self.lbl_tiempo.pack(pady=(14, 0))
        self.lbl_info = tk.Label(derecha, text="", font=("Georgia", 10, "italic"),
                                 bg=PAPEL, fg=GRIS)
        self.lbl_info.pack(pady=(0, 10))

        teclado = tk.Frame(derecha, bg=PAPEL)
        teclado.pack()
        for n in range(1, 10):
            tecla = self.boton(teclado, str(n), lambda n=n: self.poner(n), grande=True)
            tecla.grid(row=(n - 1) // 3, column=(n - 1) % 3, padx=3, pady=3)

        herramientas = tk.Frame(derecha, bg=PAPEL)
        herramientas.pack(pady=(12, 0), fill="x")
        self.btn_lapiz = self.boton(herramientas, "Lápiz: no", self.alternar_lapiz)
        self.btn_lapiz.pack(fill="x", pady=3)
        self.boton(herramientas, "Borrar", self.borrar).pack(fill="x", pady=3)
        self.boton(herramientas, "Pista", self.pista).pack(fill="x", pady=3)
        self.boton(herramientas, "Deshacer", self.deshacer).pack(fill="x", pady=3)
        self.boton(herramientas, "Nuevo juego", self.nuevo_juego).pack(fill="x", pady=(10, 3))

        root.bind("<Key>", self.tecla)
        root.bind("<Control-z>", lambda e: self.deshacer())
        self.nuevo_juego()

    def boton(self, padre, texto, comando, grande=False):
        boton = tk.Label(padre, text=texto, bg=PAPEL, fg=TINTA, cursor="hand2",
                         font=("Georgia", 18, "bold") if grande else ("Georgia", 11),
                         width=3 if grande else 0, padx=0 if grande else 12,
                         pady=2 if grande else 5, highlightbackground=TINTA,
                         highlightthickness=1)
        boton.bind("<Button-1>", lambda e: comando())
        boton.bind("<Enter>", lambda e: boton.config(bg=HOVER) if boton.cget("bg") == PAPEL else None)
        boton.bind("<Leave>", lambda e: boton.config(bg=PAPEL) if boton.cget("bg") == HOVER else None)
        return boton

    def cambiar_nivel(self, nombre):
        self.nivel = nombre
        self.nuevo_juego()

    def nuevo_juego(self):
        if self.id_tiempo:
            self.root.after_cancel(self.id_tiempo)
            self.id_tiempo = None
        self.lienzo.delete("all")
        self.lienzo.create_text(M + 4.5 * CELDA, M + 4.5 * CELDA, text="Preparando tablero...",
                                font=("Georgia", 16, "italic"), fill=GRIS)
        self.root.update_idletasks()

        self.puzzle, self.solucion = generar(PISTAS[self.nivel])
        self.dados = [[v != 0 for v in fila] for fila in self.puzzle]
        self.valores = [fila[:] for fila in self.puzzle]
        self.notas = [[set() for _ in range(9)] for _ in range(9)]
        self.pistas_usadas = 0
        self.celdas_pista = set()
        self.historial = []
        self.estado = "jugando"
        self.tiempo = 0
        self.lapiz = False
        self.btn_lapiz.config(text="Lápiz: no")

        vacias = [(r, c) for r in range(9) for c in range(9) if not self.dados[r][c]]
        self.sel = vacias[0] if vacias else (4, 4)

        for nombre, boton in self.botones_nivel.items():
            if nombre == self.nivel:
                boton.config(bg=TINTA, fg=PAPEL)
            else:
                boton.config(bg=PAPEL, fg=TINTA)
        self.lbl_tiempo.config(text="00:00")
        self.lbl_info.config(text="")
        self.dibujar()
        self.id_tiempo = self.root.after(1000, self.tic)

    def tic(self):
        if self.estado != "jugando":
            return
        self.tiempo += 1
        self.lbl_tiempo.config(text=f"{self.tiempo // 60:02d}:{self.tiempo % 60:02d}")
        self.id_tiempo = self.root.after(1000, self.tic)

    def clic(self, evento):
        c = (evento.x - M) // CELDA
        r = (evento.y - M) // CELDA
        if 0 <= r < 9 and 0 <= c < 9:
            self.sel = (r, c)
            self.dibujar()

    def tecla(self, evento):
        if evento.char and evento.char in "123456789":
            self.poner(int(evento.char))
            return
        mover = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
        if evento.keysym in mover:
            dr, dc = mover[evento.keysym]
            r, c = self.sel
            self.sel = ((r + dr) % 9, (c + dc) % 9)
            self.dibujar()
        elif evento.keysym in ("BackSpace", "Delete") or evento.char == "0":
            self.borrar()
        elif evento.char in ("n", "N"):
            self.alternar_lapiz()

    def alternar_lapiz(self):
        self.lapiz = not self.lapiz
        self.btn_lapiz.config(text="Lápiz: sí" if self.lapiz else "Lápiz: no")

    def guardar(self, r, c):
        self.historial.append((r, c, self.valores[r][c], set(self.notas[r][c]),
                               (r, c) in self.celdas_pista))

    def poner(self, n):
        if self.estado != "jugando":
            return
        r, c = self.sel
        if self.dados[r][c]:
            return
        if self.lapiz:
            if self.valores[r][c]:
                return
            self.guardar(r, c)
            if n in self.notas[r][c]:
                self.notas[r][c].discard(n)
            else:
                self.notas[r][c].add(n)
        else:
            self.guardar(r, c)
            self.valores[r][c] = 0 if self.valores[r][c] == n else n
            self.notas[r][c].clear()
            self.celdas_pista.discard((r, c))
        self.lbl_info.config(text="")
        self.dibujar()
        self.verificar()

    def borrar(self):
        if self.estado != "jugando":
            return
        r, c = self.sel
        if self.dados[r][c] or not (self.valores[r][c] or self.notas[r][c]):
            return
        self.guardar(r, c)
        self.valores[r][c] = 0
        self.notas[r][c].clear()
        self.celdas_pista.discard((r, c))
        self.dibujar()

    def pista(self):
        if self.estado != "jugando":
            return
        r, c = self.sel
        if self.dados[r][c] or self.valores[r][c] == self.solucion[r][c]:
            self.lbl_info.config(text="Elige una casilla vacía o incorrecta")
            return
        self.guardar(r, c)
        self.valores[r][c] = self.solucion[r][c]
        self.notas[r][c].clear()
        self.celdas_pista.add((r, c))
        self.pistas_usadas += 1
        self.lbl_info.config(text=f"Pistas usadas: {self.pistas_usadas}")
        self.dibujar()
        self.verificar()

    def deshacer(self):
        if self.estado != "jugando" or not self.historial:
            return
        r, c, valor, notas, era_pista = self.historial.pop()
        self.valores[r][c] = valor
        self.notas[r][c] = notas
        if era_pista:
            self.celdas_pista.add((r, c))
        else:
            self.celdas_pista.discard((r, c))
        self.sel = (r, c)
        self.dibujar()

    def conflictos(self):
        malas = set()
        grupos = []
        for i in range(9):
            grupos.append([(i, c) for c in range(9)])
            grupos.append([(r, i) for r in range(9)])
            fr, fc = i // 3 * 3, i % 3 * 3
            grupos.append([(fr + a, fc + b) for a in range(3) for b in range(3)])
        for grupo in grupos:
            vistos = {}
            for r, c in grupo:
                v = self.valores[r][c]
                if v:
                    vistos.setdefault(v, []).append((r, c))
            for lugares in vistos.values():
                if len(lugares) > 1:
                    malas.update(lugares)
        return {(r, c) for r, c in malas if not self.dados[r][c]}

    def verificar(self):
        if all(self.valores[r][c] == self.solucion[r][c] for r in range(9) for c in range(9)):
            self.ganar()

    def ganar(self):
        self.estado = "ganado"
        if self.id_tiempo:
            self.root.after_cancel(self.id_tiempo)
            self.id_tiempo = None
        self.dibujar()
        cx = cy = M + 4.5 * CELDA
        self.lienzo.create_rectangle(cx - 190, cy - 70, cx + 190, cy + 70,
                                     fill=HOJA, outline=TINTA, width=3)
        self.lienzo.create_rectangle(cx - 182, cy - 62, cx + 182, cy + 62,
                                     fill="", outline=TINTA, width=1)
        self.lienzo.create_text(cx, cy - 26, text="¡Resuelto!", font=("Georgia", 30, "bold"),
                                fill=TINTA)
        minutos, segundos = divmod(self.tiempo, 60)
        self.lienzo.create_text(cx, cy + 14, font=("Georgia", 12, "italic"), fill=GRIS,
                                text=f"Tiempo {minutos:02d}:{segundos:02d} · "
                                     f"{self.pistas_usadas} pista(s) · nivel {self.nivel}")
        self.lienzo.create_text(cx, cy + 40, text="Pulsa «Nuevo juego» para otra partida",
                                font=("Georgia", 10), fill=GRIS)

    def dibujar(self):
        t = self.lienzo
        t.delete("all")
        sr, sc = self.sel
        seleccionado = self.valores[sr][sc]
        malas = self.conflictos()

        for r in range(9):
            for c in range(9):
                x1 = M + c * CELDA
                y1 = M + r * CELDA
                fondo = HOJA
                if r == sr or c == sc or (r // 3 == sr // 3 and c // 3 == sc // 3):
                    fondo = RELACIONADA
                if seleccionado and self.valores[r][c] == seleccionado:
                    fondo = IGUAL
                if (r, c) == self.sel:
                    fondo = SELECCION
                if (r, c) in malas:
                    fondo = ERROR_FONDO
                t.create_rectangle(x1, y1, x1 + CELDA, y1 + CELDA, fill=fondo, outline="")

                valor = self.valores[r][c]
                if valor:
                    if self.dados[r][c]:
                        color, fuente = TINTA, ("Georgia", 24, "bold")
                    elif (r, c) in malas:
                        color, fuente = ROJO, ("Georgia", 24)
                    elif (r, c) in self.celdas_pista:
                        color, fuente = PISTA, ("Georgia", 24, "italic")
                    else:
                        color, fuente = LAPIZ, ("Georgia", 24)
                    t.create_text(x1 + CELDA / 2, y1 + CELDA / 2, text=str(valor),
                                  fill=color, font=fuente)
                else:
                    for n in self.notas[r][c]:
                        nx = x1 + CELDA * ((n - 1) % 3 + 0.5) / 3
                        ny = y1 + CELDA * ((n - 1) // 3 + 0.5) / 3
                        t.create_text(nx, ny, text=str(n), fill=GRIS, font=("Georgia", 9))

        for i in range(10):
            fino = i % 3 != 0
            color = LINEA_FINA if fino else TINTA
            ancho = 1 if fino else 3
            t.create_line(M + i * CELDA, M, M + i * CELDA, M + 9 * CELDA, fill=color, width=ancho)
            t.create_line(M, M + i * CELDA, M + 9 * CELDA, M + i * CELDA, fill=color, width=ancho)


if __name__ == "__main__":
    ventana = tk.Tk()
    SudokuApp(ventana)
    ventana.mainloop()
