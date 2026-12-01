import math
import unicodedata
import tkinter as tk
from tkinter import ttk
from collections import Counter, defaultdict, namedtuple

Pelicula = namedtuple("Pelicula", "titulo anio director generos claves rating")

DATOS = [
    ("El Padrino", 1972, "Francis Ford Coppola", "Drama, Crimen", "mafia, familia, poder", 9.2),
    ("Pulp Fiction", 1994, "Quentin Tarantino", "Crimen, Drama", "gánsteres, violencia, humor negro", 8.9),
    ("El Caballero de la Noche", 2008, "Christopher Nolan", "Acción, Crimen, Drama", "superhéroes, caos, justicia", 9.0),
    ("Inception", 2010, "Christopher Nolan", "Ciencia ficción, Acción, Suspenso", "sueños, mente, robo", 8.8),
    ("Interestelar", 2014, "Christopher Nolan", "Ciencia ficción, Drama, Aventura", "espacio, tiempo, familia", 8.7),
    ("Matrix", 1999, "Lana y Lilly Wachowski", "Ciencia ficción, Acción", "realidad virtual, rebelión, filosofía", 8.7),
    ("El Señor de los Anillos: La Comunidad del Anillo", 2001, "Peter Jackson", "Fantasía, Aventura, Acción", "magia, viaje, épica", 8.9),
    ("Star Wars: Una nueva esperanza", 1977, "George Lucas", "Ciencia ficción, Aventura, Fantasía", "espacio, rebelión, épica", 8.6),
    ("Volver al Futuro", 1985, "Robert Zemeckis", "Ciencia ficción, Comedia, Aventura", "viajes en el tiempo, familia, años 80", 8.5),
    ("Jurassic Park", 1993, "Steven Spielberg", "Aventura, Ciencia ficción, Suspenso", "dinosaurios, genética, supervivencia", 8.2),
    ("Titanic", 1997, "James Cameron", "Romance, Drama", "barco, tragedia, amor", 7.9),
    ("Forrest Gump", 1994, "Robert Zemeckis", "Drama, Comedia, Romance", "historia, amistad, destino", 8.8),
    ("La lista de Schindler", 1993, "Steven Spielberg", "Drama, Historia, Guerra", "holocausto, supervivencia, segunda guerra mundial", 9.0),
    ("Salvando al soldado Ryan", 1998, "Steven Spielberg", "Guerra, Drama, Acción", "segunda guerra mundial, rescate, soldados", 8.6),
    ("Gladiador", 2000, "Ridley Scott", "Acción, Drama, Historia", "roma, venganza, arena", 8.5),
    ("Alien", 1979, "Ridley Scott", "Ciencia ficción, Terror", "espacio, monstruo, supervivencia", 8.5),
    ("Blade Runner", 1982, "Ridley Scott", "Ciencia ficción, Suspenso, Drama", "androides, futuro distópico, identidad", 8.1),
    ("Terminator 2: El juicio final", 1991, "James Cameron", "Acción, Ciencia ficción", "robots, futuro distópico, persecución", 8.6),
    ("El silencio de los inocentes", 1991, "Jonathan Demme", "Suspenso, Terror, Crimen", "asesino en serie, psicología, investigación", 8.6),
    ("Seven", 1995, "David Fincher", "Crimen, Suspenso, Drama", "asesino en serie, investigación, oscuro", 8.6),
    ("El club de la pelea", 1999, "David Fincher", "Drama, Suspenso", "identidad, rebelión, giro final", 8.8),
    ("Perdida", 2014, "David Fincher", "Suspenso, Drama, Misterio", "matrimonio, desaparición, giro final", 8.1),
    ("Shutter Island", 2010, "Martin Scorsese", "Suspenso, Misterio, Drama", "psiquiátrico, investigación, giro final", 8.2),
    ("Los Infiltrados", 2006, "Martin Scorsese", "Crimen, Suspenso, Drama", "policía encubierto, mafia, traición", 8.5),
    ("Taxi Driver", 1976, "Martin Scorsese", "Drama, Crimen", "soledad, ciudad, violencia", 8.2),
    ("Buenos muchachos", 1990, "Martin Scorsese", "Crimen, Drama, Biografía", "mafia, ascenso y caída, familia", 8.7),
    ("Toy Story", 1995, "John Lasseter", "Animación, Aventura, Comedia, Familia", "juguetes, amistad, infancia", 8.3),
    ("El Rey León", 1994, "Roger Allers y Rob Minkoff", "Animación, Drama, Familia, Aventura", "realeza, venganza, crecer", 8.5),
    ("Buscando a Nemo", 2003, "Andrew Stanton", "Animación, Aventura, Familia, Comedia", "océano, padre e hijo, viaje", 8.2),
    ("Shrek", 2001, "Andrew Adamson y Vicky Jenson", "Animación, Comedia, Fantasía, Familia", "cuentos de hadas, parodia, amistad", 7.9),
    ("El viaje de Chihiro", 2001, "Hayao Miyazaki", "Animación, Fantasía, Aventura, Familia", "espíritus, magia, Japón", 8.6),
    ("Mi vecino Totoro", 1988, "Hayao Miyazaki", "Animación, Fantasía, Familia", "naturaleza, infancia, espíritus", 8.1),
    ("Coco", 2017, "Lee Unkrich", "Animación, Familia, Fantasía, Aventura", "música, familia, Día de Muertos", 8.4),
    ("Up", 2009, "Pete Docter", "Animación, Aventura, Comedia, Familia", "vejez, globos, amistad", 8.3),
    ("Intensamente", 2015, "Pete Docter", "Animación, Comedia, Familia, Aventura", "emociones, infancia, mente", 8.1),
    ("Parásitos", 2019, "Bong Joon-ho", "Drama, Suspenso, Comedia", "desigualdad, familia, giro final", 8.5),
    ("El laberinto del fauno", 2006, "Guillermo del Toro", "Fantasía, Drama, Guerra", "fantasía oscura, España, infancia", 8.2),
    ("La forma del agua", 2017, "Guillermo del Toro", "Fantasía, Romance, Drama", "criatura, guerra fría, amor", 7.3),
    ("Amélie", 2001, "Jean-Pierre Jeunet", "Comedia, Romance", "París, ternura, excéntricos", 8.3),
    ("Cinema Paradiso", 1988, "Giuseppe Tornatore", "Drama, Romance", "cine, infancia, nostalgia", 8.5),
    ("La vida es bella", 1997, "Roberto Benigni", "Comedia, Drama, Guerra", "holocausto, padre e hijo, humor", 8.6),
    ("Eterno resplandor de una mente sin recuerdos", 2004, "Michel Gondry", "Romance, Ciencia ficción, Drama", "memoria, ruptura, amor", 8.3),
    ("La La Land", 2016, "Damien Chazelle", "Musical, Romance, Drama, Comedia", "jazz, sueños, Los Ángeles", 8.0),
    ("Whiplash", 2014, "Damien Chazelle", "Drama, Música", "batería, obsesión, mentor", 8.5),
    ("Bohemian Rhapsody", 2018, "Bryan Singer", "Biografía, Drama, Música", "Queen, rock, fama", 7.9),
    ("Mad Max: Furia en el camino", 2015, "George Miller", "Acción, Aventura, Ciencia ficción", "post-apocalipsis, persecución, desierto", 8.1),
    ("John Wick", 2014, "Chad Stahelski", "Acción, Crimen, Suspenso", "asesino, venganza, mafia", 7.4),
    ("Misión Imposible: Repercusión", 2018, "Christopher McQuarrie", "Acción, Aventura, Suspenso", "espías, persecución, misión", 7.7),
    ("Casino Royale", 2006, "Martin Campbell", "Acción, Aventura, Suspenso", "espías, póker, traición", 8.0),
    ("Los Vengadores", 2012, "Joss Whedon", "Acción, Ciencia ficción, Aventura", "superhéroes, equipo, invasión alienígena", 8.0),
    ("Avengers: Endgame", 2019, "Anthony y Joe Russo", "Acción, Ciencia ficción, Aventura, Drama", "superhéroes, viajes en el tiempo, equipo", 8.4),
    ("Iron Man", 2008, "Jon Favreau", "Acción, Ciencia ficción, Aventura", "superhéroes, tecnología, millonario", 7.9),
    ("El Resplandor", 1980, "Stanley Kubrick", "Terror, Suspenso, Drama", "hotel, locura, invierno", 8.4),
    ("2001: Odisea del espacio", 1968, "Stanley Kubrick", "Ciencia ficción, Aventura, Misterio", "espacio, inteligencia artificial, evolución", 8.3),
    ("Psicosis", 1960, "Alfred Hitchcock", "Terror, Suspenso, Misterio", "motel, giro final, asesino", 8.5),
    ("La ventana indiscreta", 1954, "Alfred Hitchcock", "Misterio, Suspenso, Romance", "vecinos, asesinato, investigación", 8.5),
    ("Hereditary", 2018, "Ari Aster", "Terror, Drama, Misterio", "familia, ocultismo, duelo", 7.3),
    ("Get Out", 2017, "Jordan Peele", "Terror, Misterio, Suspenso", "racismo, sátira, giro final", 7.7),
    ("Un lugar en silencio", 2018, "John Krasinski", "Terror, Ciencia ficción, Drama", "monstruos, silencio, familia", 7.5),
    ("Superbad", 2007, "Greg Mottola", "Comedia", "adolescentes, amistad, fiesta", 7.6),
    ("¿Qué pasó ayer?", 2009, "Todd Phillips", "Comedia", "despedida de soltero, Las Vegas, amigos", 7.7),
    ("Mi pobre angelito", 1990, "Chris Columbus", "Comedia, Familia, Aventura", "Navidad, niño, ladrones", 7.7),
    ("El gran hotel Budapest", 2014, "Wes Anderson", "Comedia, Aventura, Drama, Crimen", "hotel, excéntricos, Europa", 8.1),
    ("Rocky", 1976, "John G. Avildsen", "Drama, Deporte", "boxeo, superación, underdog", 8.1),
    ("El bueno, el malo y el feo", 1966, "Sergio Leone", "Western, Aventura", "pistoleros, desierto, tesoro", 8.8),
    ("Django sin cadenas", 2012, "Quentin Tarantino", "Western, Drama, Acción", "venganza, esclavitud, cazarrecompensas", 8.5),
    ("Sin perdón", 1992, "Clint Eastwood", "Western, Drama", "venganza, vejez, justicia", 8.2),
    ("Heat", 1995, "Michael Mann", "Crimen, Acción, Suspenso", "robo, policía, ciudad", 8.3),
    ("El discurso del rey", 2010, "Tom Hooper", "Drama, Historia, Biografía", "realeza, amistad, superación", 8.0),
    ("Una mente brillante", 2001, "Ron Howard", "Drama, Biografía, Romance", "matemáticas, genio, superación", 8.2),
    ("En busca de la felicidad", 2006, "Gabriele Muccino", "Drama, Biografía", "padre e hijo, superación, trabajo", 8.0),
    ("Spider-Man: Un nuevo universo", 2018, "Bob Persichetti, Peter Ramsey y Rodney Rothman", "Animación, Acción, Ciencia ficción, Aventura", "superhéroes, multiverso, adolescencia", 8.4),
    ("Harry Potter y la piedra filosofal", 2001, "Chris Columbus", "Fantasía, Aventura, Familia", "magia, escuela, amistad", 7.6),
    ("Piratas del Caribe: La maldición de la Perla Negra", 2003, "Gore Verbinski", "Aventura, Fantasía, Acción, Comedia", "piratas, maldición, mar", 8.1),
    ("Indiana Jones: En busca del arca perdida", 1981, "Steven Spielberg", "Aventura, Acción", "arqueología, nazis, tesoro", 8.4),
    ("Tiburón", 1975, "Steven Spielberg", "Suspenso, Aventura, Terror", "tiburón, playa, supervivencia", 8.1),
    ("E.T. el extraterrestre", 1982, "Steven Spielberg", "Ciencia ficción, Familia, Aventura", "extraterrestre, amistad, infancia", 7.9),
    ("Gravedad", 2013, "Alfonso Cuarón", "Ciencia ficción, Suspenso, Drama", "espacio, supervivencia, soledad", 7.7),
    ("Y tu mamá también", 2001, "Alfonso Cuarón", "Drama, Comedia, Romance", "viaje, adolescentes, México", 7.6),
    ("Amores perros", 2000, "Alejandro González Iñárritu", "Drama, Crimen, Suspenso", "perros, México, destinos cruzados", 8.0),
    ("Roma", 2018, "Alfonso Cuarón", "Drama, Historia", "México, familia, empleada doméstica", 7.7),
]

PELICULAS = [Pelicula(t, a, d, tuple(g.split(", ")), tuple(k.split(", ")), r)
             for t, a, d, g, k, r in DATOS]
GENEROS = sorted({g for p in PELICULAS for g in p.generos})

PESO_GENERO = 1.0
PESO_CLAVE = 0.7
PESO_DIRECTOR = 0.8
PESO_DECADA = 0.3

EPOCAS = {
    "Todas": (1900, 2100),
    "Clásicas (antes de 1980)": (1900, 1979),
    "1980 - 1999": (1980, 1999),
    "2000 - 2009": (2000, 2009),
    "2010 en adelante": (2010, 2100),
}

FONDO = "#1a0608"
PANEL = "#2b0d12"
TARJETA = "#3a1219"
DORADO = "#e6b422"
DORADO_OSC = "#8a6d1b"
CREMA = "#f5e6c8"
TENUE = "#b9a483"
ROJO = "#8c1c2b"


def sin_acentos(texto):
    normal = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in normal if unicodedata.category(c) != "Mn")


def caracteristicas(p):
    f = {}
    for g in p.generos:
        f["g:" + g] = PESO_GENERO
    for k in p.claves:
        f["k:" + k] = PESO_CLAVE
    f["d:" + p.director] = PESO_DIRECTOR
    f["e:" + str(p.anio // 10 * 10)] = PESO_DECADA
    return f


def construir_vectores():
    docs = {p.titulo: caracteristicas(p) for p in PELICULAS}
    frecuencia = Counter(f for v in docs.values() for f in v)
    n = len(PELICULAS)
    idf = {f: math.log(n / c) + 1 for f, c in frecuencia.items()}
    for v in docs.values():
        for f in v:
            v[f] *= idf[f]
    normas = {t: math.sqrt(sum(w * w for w in v.values())) for t, v in docs.items()}
    return docs, idf, normas


VECTORES, IDF, NORMAS = construir_vectores()


def coseno(a, na, b, nb):
    if not na or not nb:
        return 0.0
    if len(a) > len(b):
        a, b = b, a
    return sum(w * b.get(f, 0.0) for f, w in a.items()) / (na * nb)


def perfil(favoritas, generos):
    p = defaultdict(float)
    for titulo in favoritas:
        for f, w in VECTORES[titulo].items():
            p[f] += w / len(favoritas)
    for g in generos:
        p["g:" + g] += 1.5 * IDF.get("g:" + g, 1.0)
    return p


def explicar(p, prof, favoritas):
    v = VECTORES[p.titulo]
    comunes = sorted(((prof[f] * w, f) for f, w in v.items()
                      if f in prof and not f.startswith("e:")), reverse=True)[:4]
    generos = [f[2:] for _, f in comunes if f.startswith("g:")]
    temas = [f[2:] for _, f in comunes if f.startswith("k:")]
    directores = [f[2:] for _, f in comunes if f.startswith("d:")]
    partes = []
    if generos:
        partes.append("género " + ", ".join(generos))
    if temas:
        partes.append("tema " + ", ".join(temas))
    if directores:
        partes.append("mismo director: " + directores[0])
    texto = " · ".join(partes)
    if favoritas:
        parecida = max(favoritas, key=lambda t: coseno(VECTORES[t], NORMAS[t], v, NORMAS[p.titulo]))
        texto = f"Se parece a «{parecida}»" + (f" · {texto}" if texto else "")
    return texto or "Encaja con lo que buscas"


def obtener_recomendaciones(favoritas, generos, epoca="Todas", rating_min=7.0,
                            evitar=None, cantidad=10):
    desde, hasta = EPOCAS[epoca]
    candidatas = [p for p in PELICULAS
                  if p.titulo not in favoritas
                  and desde <= p.anio <= hasta
                  and p.rating >= rating_min
                  and (evitar is None or evitar not in p.generos)]

    if not favoritas and not generos:
        mejores = sorted(candidatas, key=lambda p: -p.rating)[:cantidad]
        return [(p, None, "Entre las mejor valoradas del catálogo") for p in mejores]

    prof = perfil(favoritas, generos)
    norma_perfil = math.sqrt(sum(w * w for w in prof.values()))
    puntuadas = []
    for p in candidatas:
        cos = coseno(prof, norma_perfil, VECTORES[p.titulo], NORMAS[p.titulo])
        if cos <= 0:
            continue
        calidad = min(1.0, max(0.0, (p.rating - 6) / 4))
        puntuadas.append((0.8 * cos + 0.2 * calidad, p))
    puntuadas.sort(key=lambda x: -x[0])
    puntuadas = puntuadas[:cantidad]
    if not puntuadas:
        return []
    mejor = puntuadas[0][0]
    return [(p, s / mejor, explicar(p, prof, favoritas)) for s, p in puntuadas]


class App:
    def __init__(self, root):
        self.root = root
        root.title("Cinemateca - Recomendador de películas")
        root.configure(bg=FONDO)
        root.resizable(False, False)

        self.favoritas = []
        self.visibles = []
        self.busqueda = tk.StringVar()
        self.busqueda.trace_add("write", lambda *a: self.llenar_catalogo())
        self.vars_generos = {g: tk.BooleanVar() for g in GENEROS}
        self.epoca = tk.StringVar(value="Todas")
        self.evitar = tk.StringVar(value="Ninguno")
        self.estilos()

        tk.Label(root, text="★  CINEMATECA  ★", font=("Georgia", 26, "bold"),
                 bg=FONDO, fg=DORADO).pack(pady=(14, 0))
        tk.Label(root, text="Dime qué películas te gustaron y te sugiero qué ver esta noche",
                 font=("Georgia", 11, "italic"), bg=FONDO, fg=TENUE).pack()
        tk.Frame(root, bg=DORADO, height=2).pack(fill="x", padx=24, pady=10)

        cuerpo = tk.Frame(root, bg=FONDO)
        cuerpo.pack(padx=14, pady=(0, 18))
        c1 = self.panel(cuerpo, "1 · Tus favoritas", 0)
        c2 = self.panel(cuerpo, "2 · Gustos y filtros", 1)
        c3 = self.panel(cuerpo, "3 · Para ti", 2)

        self.construir_favoritas(c1)
        self.construir_filtros(c2)
        self.construir_resultados(c3)

        self.llenar_catalogo()
        self.recomendar()

    def estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TCombobox", fieldbackground=FONDO, background=FONDO,
                         foreground=CREMA, arrowcolor=DORADO, bordercolor=DORADO_OSC, padding=4)
        estilo.map("TCombobox", fieldbackground=[("readonly", FONDO)],
                   foreground=[("readonly", CREMA)],
                   selectbackground=[("readonly", FONDO)],
                   selectforeground=[("readonly", CREMA)])
        estilo.configure("Vertical.TScrollbar", background=DORADO_OSC, troughcolor=FONDO,
                         arrowcolor=CREMA, bordercolor=FONDO)
        self.root.option_add("*TCombobox*Listbox.background", FONDO)
        self.root.option_add("*TCombobox*Listbox.foreground", CREMA)
        self.root.option_add("*TCombobox*Listbox.selectBackground", ROJO)
        self.root.option_add("*TCombobox*Listbox.selectForeground", CREMA)

    def panel(self, padre, titulo, columna):
        marco = tk.Frame(padre, bg=PANEL, padx=16, pady=14)
        marco.grid(row=0, column=columna, sticky="ns", padx=7)
        tk.Label(marco, text=titulo, font=("Georgia", 13, "bold"),
                 bg=PANEL, fg=DORADO).pack(anchor="w", pady=(0, 10))
        return marco

    def etiqueta(self, padre, texto):
        tk.Label(padre, text=texto, font=("Segoe UI", 10), bg=PANEL, fg=TENUE).pack(anchor="w")

    def boton(self, padre, texto, comando, principal=False):
        if principal:
            boton = tk.Label(padre, text=texto, font=("Georgia", 12, "bold"), bg=DORADO,
                             fg=FONDO, padx=16, pady=8, cursor="hand2")
        else:
            boton = tk.Label(padre, text=texto, font=("Segoe UI", 10, "bold"), bg=PANEL,
                             fg=DORADO, highlightbackground=DORADO_OSC, highlightthickness=1,
                             padx=10, pady=4, cursor="hand2")
        boton.bind("<Button-1>", lambda e: comando())
        return boton

    def lista(self, padre, alto):
        marco = tk.Frame(padre, bg=PANEL)
        marco.pack(fill="x", pady=(2, 6))
        lista = tk.Listbox(marco, height=alto, width=38, bg=FONDO, fg=CREMA,
                           selectbackground=ROJO, selectforeground=CREMA, bd=0,
                           highlightthickness=1, highlightbackground=DORADO_OSC,
                           highlightcolor=DORADO, activestyle="none",
                           font=("Segoe UI", 10), exportselection=False)
        barra = ttk.Scrollbar(marco, orient="vertical", command=lista.yview)
        lista.config(yscrollcommand=barra.set)
        lista.pack(side="left", fill="x", expand=True)
        barra.pack(side="left", fill="y")
        return lista

    def construir_favoritas(self, c1):
        self.etiqueta(c1, "Buscar en el catálogo")
        tk.Entry(c1, textvariable=self.busqueda, bg=FONDO, fg=CREMA, insertbackground=CREMA,
                 relief="flat", highlightthickness=1, highlightbackground=DORADO_OSC,
                 highlightcolor=DORADO, font=("Segoe UI", 10)).pack(fill="x", pady=(2, 8), ipady=4)
        self.lista_catalogo = self.lista(c1, 10)
        self.lista_catalogo.bind("<Double-Button-1>", lambda e: self.agregar())
        self.boton(c1, "+ Agregar a favoritas", self.agregar).pack(anchor="w", pady=(0, 12))

        self.etiqueta(c1, "Tus favoritas (máximo 8)")
        self.lista_favoritas = self.lista(c1, 6)
        self.lista_favoritas.bind("<Double-Button-1>", lambda e: self.quitar())
        self.boton(c1, "- Quitar seleccionada", self.quitar).pack(anchor="w")

    def construir_filtros(self, c2):
        self.etiqueta(c2, "Géneros que se te antojan")
        rejilla = tk.Frame(c2, bg=PANEL)
        rejilla.pack(anchor="w", pady=(4, 12))
        for i, genero in enumerate(GENEROS):
            tk.Checkbutton(rejilla, text=genero, variable=self.vars_generos[genero],
                           bg=PANEL, fg=CREMA, selectcolor=FONDO, activebackground=PANEL,
                           activeforeground=DORADO, font=("Segoe UI", 10), anchor="w",
                           highlightthickness=0, bd=0).grid(row=i // 3, column=i % 3,
                                                            sticky="w", padx=(0, 10))

        self.etiqueta(c2, "Época")
        ttk.Combobox(c2, textvariable=self.epoca, values=list(EPOCAS), state="readonly",
                     width=30).pack(anchor="w", pady=(2, 10))

        self.etiqueta(c2, "Calificación mínima")
        self.escala = tk.Scale(c2, from_=7.0, to=9.0, resolution=0.1, orient="horizontal",
                               length=260, bg=PANEL, fg=DORADO, troughcolor=FONDO, bd=0,
                               highlightthickness=0, activebackground=DORADO,
                               font=("Segoe UI", 9))
        self.escala.pack(anchor="w", pady=(0, 6))

        self.etiqueta(c2, "Evitar género")
        ttk.Combobox(c2, textvariable=self.evitar, values=["Ninguno"] + GENEROS,
                     state="readonly", width=30).pack(anchor="w", pady=(2, 16))

        self.boton(c2, "RECOMENDAR", self.recomendar, principal=True).pack(fill="x")
        tk.Label(c2, text="Calificaciones aproximadas, basadas en valoraciones públicas.",
                 font=("Segoe UI", 8), bg=PANEL, fg=TENUE, wraplength=270,
                 justify="left").pack(anchor="w", pady=(10, 0))

    def construir_resultados(self, c3):
        marco = tk.Frame(c3, bg=PANEL)
        marco.pack()
        self.canvas_res = tk.Canvas(marco, width=460, height=560, bg=PANEL, highlightthickness=0)
        barra = ttk.Scrollbar(marco, orient="vertical", command=self.canvas_res.yview)
        self.canvas_res.configure(yscrollcommand=barra.set)
        self.canvas_res.pack(side="left")
        barra.pack(side="left", fill="y")

        self.interior = tk.Frame(self.canvas_res, bg=PANEL)
        self.ventana_res = self.canvas_res.create_window((0, 0), window=self.interior, anchor="nw")
        self.canvas_res.bind("<Configure>", lambda e: self.canvas_res.itemconfigure(
            self.ventana_res, width=e.width))
        self.interior.bind("<Configure>", lambda e: self.canvas_res.configure(
            scrollregion=self.canvas_res.bbox("all")))
        self.canvas_res.bind("<Enter>", self.activar_rueda)
        self.canvas_res.bind("<Leave>", self.desactivar_rueda)

    def activar_rueda(self, evento):
        self.canvas_res.bind_all("<MouseWheel>", self.rueda)
        self.canvas_res.bind_all("<Button-4>", lambda e: self.canvas_res.yview_scroll(-1, "units"))
        self.canvas_res.bind_all("<Button-5>", lambda e: self.canvas_res.yview_scroll(1, "units"))

    def desactivar_rueda(self, evento):
        self.canvas_res.unbind_all("<MouseWheel>")
        self.canvas_res.unbind_all("<Button-4>")
        self.canvas_res.unbind_all("<Button-5>")

    def rueda(self, evento):
        self.canvas_res.yview_scroll(-1 if evento.delta > 0 else 1, "units")

    def llenar_catalogo(self):
        texto = sin_acentos(self.busqueda.get().strip())
        self.visibles = sorted((p for p in PELICULAS
                                if texto in sin_acentos(p.titulo)
                                or texto in sin_acentos(p.director)),
                               key=lambda p: p.titulo)
        self.lista_catalogo.delete(0, "end")
        for p in self.visibles:
            self.lista_catalogo.insert("end", f"{p.titulo} ({p.anio})")

    def agregar(self):
        seleccion = self.lista_catalogo.curselection()
        if not seleccion or len(self.favoritas) >= 8:
            return
        titulo = self.visibles[seleccion[0]].titulo
        if titulo not in self.favoritas:
            self.favoritas.append(titulo)
            self.refrescar_favoritas()

    def quitar(self):
        seleccion = self.lista_favoritas.curselection()
        if seleccion:
            del self.favoritas[seleccion[0]]
            self.refrescar_favoritas()

    def refrescar_favoritas(self):
        self.lista_favoritas.delete(0, "end")
        for titulo in self.favoritas:
            self.lista_favoritas.insert("end", f"{titulo} ({POR_TITULO[titulo].anio})")

    def recomendar(self):
        generos = [g for g, var in self.vars_generos.items() if var.get()]
        evitar = self.evitar.get()
        resultados = obtener_recomendaciones(
            self.favoritas, generos, self.epoca.get(), self.escala.get(),
            None if evitar == "Ninguno" else evitar)
        self.mostrar(resultados, bool(self.favoritas or generos))

    def mostrar(self, resultados, personalizado):
        for hijo in self.interior.winfo_children():
            hijo.destroy()

        titulo = "Hecho a tu medida" if personalizado else "Las mejor valoradas"
        tk.Label(self.interior, text=titulo, font=("Georgia", 12, "italic"),
                 bg=PANEL, fg=TENUE).pack(anchor="w", pady=(0, 4))

        if not resultados:
            tk.Label(self.interior, text="No encontré coincidencias con esos filtros.\n"
                     "Prueba con otra época, baja la calificación mínima o quita géneros.",
                     font=("Segoe UI", 10), bg=PANEL, fg=CREMA, justify="left",
                     wraplength=400).pack(anchor="w", pady=20)
        for lugar, (p, afinidad, razon) in enumerate(resultados, start=1):
            self.tarjeta(lugar, p, afinidad, razon)
        self.canvas_res.yview_moveto(0)

    def tarjeta(self, lugar, p, afinidad, razon):
        tarjeta = tk.Frame(self.interior, bg=TARJETA, padx=12, pady=10)
        tarjeta.pack(fill="x", pady=5, padx=(0, 6))
        tarjeta.columnconfigure(1, weight=1)

        tk.Label(tarjeta, text=str(lugar), font=("Georgia", 22, "bold"), bg=TARJETA,
                 fg=DORADO, width=2).grid(row=0, column=0, rowspan=3, sticky="n")
        tk.Label(tarjeta, text=p.titulo, font=("Georgia", 12, "bold"), bg=TARJETA, fg=CREMA,
                 wraplength=270, justify="left").grid(row=0, column=1, sticky="w")
        tk.Label(tarjeta, text=f"{p.anio} · {p.director}", font=("Segoe UI", 9), bg=TARJETA,
                 fg=TENUE, wraplength=270, justify="left").grid(row=1, column=1, sticky="w")
        tk.Label(tarjeta, text=razon, font=("Segoe UI", 9, "italic"), bg=TARJETA, fg=DORADO,
                 wraplength=270, justify="left").grid(row=2, column=1, sticky="w", pady=(4, 0))

        derecha = tk.Frame(tarjeta, bg=TARJETA)
        derecha.grid(row=0, column=2, rowspan=3, padx=(10, 0), sticky="n")
        tk.Label(derecha, text=f"★ {p.rating:.1f}", font=("Georgia", 12, "bold"),
                 bg=TARJETA, fg=DORADO).pack(anchor="e")
        if afinidad is not None:
            barra = tk.Canvas(derecha, width=70, height=8, bg=FONDO, highlightthickness=0)
            barra.create_rectangle(0, 0, 70 * afinidad, 8, fill=DORADO, outline="")
            barra.pack(pady=(6, 2))
            tk.Label(derecha, text=f"{round(afinidad * 100)}% afín", font=("Segoe UI", 8),
                     bg=TARJETA, fg=TENUE).pack(anchor="e")


POR_TITULO = {p.titulo: p for p in PELICULAS}


if __name__ == "__main__":
    ventana = tk.Tk()
    App(ventana)
    ventana.mainloop()
