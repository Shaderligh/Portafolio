import tkinter as tk
from tkinter import ttk
import unicodedata
from datetime import date

FONDO = "#1e1e2e"
PANEL = "#2a2a3d"
TEXTO = "#cdd6f4"
ACENTO = "#89b4fa"
EXITO = "#a6e3a1"
ERROR = "#f38ba8"

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio",
         "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

ESTADOS = {
    "Aguascalientes": "AS", "Baja California": "BC", "Baja California Sur": "BS",
    "Campeche": "CC", "Coahuila": "CL", "Colima": "CM", "Chiapas": "CS",
    "Chihuahua": "CH", "Ciudad de México": "DF", "Durango": "DG",
    "Guanajuato": "GT", "Guerrero": "GR", "Hidalgo": "HG", "Jalisco": "JC",
    "Estado de México": "MC", "Michoacán": "MN", "Morelos": "MS", "Nayarit": "NT",
    "Nuevo León": "NL", "Oaxaca": "OC", "Puebla": "PL", "Querétaro": "QT",
    "Quintana Roo": "QR", "San Luis Potosí": "SP", "Sinaloa": "SL", "Sonora": "SR",
    "Tabasco": "TC", "Tamaulipas": "TS", "Tlaxcala": "TL", "Veracruz": "VZ",
    "Yucatán": "YN", "Zacatecas": "ZS", "Nacido en el extranjero": "NE",
}

PALABRAS_INCONVENIENTES = {
    "BACA", "BAKA", "BUEI", "BUEY", "CACA", "CACO", "CAGA", "CAGO", "CAKA", "CAKO",
    "COGE", "COGI", "COJA", "COJE", "COJI", "COJO", "COLA", "CULO", "FALO", "FETO",
    "GETA", "GUEI", "GUEY", "JETA", "JOTO", "KACA", "KACO", "KAGA", "KAGO", "KAKA",
    "KAKO", "KOGE", "KOGI", "KOJA", "KOJE", "KOJI", "KOJO", "KOLA", "KULO", "LILO",
    "LOCA", "LOCO", "LOKA", "LOKO", "MAME", "MAMO", "MEAR", "MEAS", "MEON", "MIAR",
    "MION", "MOCO", "MOKO", "MULA", "MULO", "NACA", "NACO", "PEDA", "PEDO", "PENE",
    "PIPI", "PITO", "POPO", "PUTA", "PUTO", "QULO", "RATA", "ROBA", "ROBE", "ROBO",
    "RUIN", "SENO", "TETA", "VACA", "VAGO", "VAKA", "VUEI", "VUEY", "WUEI", "WUEY",
}

PARTICULAS = {"DA", "DAS", "DE", "DEL", "DER", "DI", "DIE", "DD", "EL", "LA",
              "LAS", "LE", "LES", "LOS", "MAC", "MC", "VAN", "VON", "Y"}
NOMBRES_COMUNES = {"JOSE", "MARIA", "MA", "J"}
VOCALES = "AEIOU"
ALFABETO_CURP = "0123456789ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


def limpiar(texto):
    resultado = []
    for c in texto.upper():
        if c == "Ñ":
            resultado.append(c)
            continue
        base = "".join(x for x in unicodedata.normalize("NFD", c)
                       if unicodedata.category(x) != "Mn")
        if base.isalpha() and base.isascii():
            resultado.append(base)
        elif c in " -/":
            resultado.append(" ")
    return " ".join("".join(resultado).split())


def palabra_significativa(texto):
    palabras = texto.split()
    for p in palabras:
        if p not in PARTICULAS:
            return p
    return palabras[0]


def nombre_significativo(nombre):
    palabras = nombre.split()
    if len(palabras) > 1 and palabras[0] in NOMBRES_COMUNES:
        palabras = palabras[1:]
    return palabra_significativa(" ".join(palabras))


def vocal_interna(palabra):
    for c in palabra[1:]:
        if c in VOCALES:
            return c
    return "X"


def consonante_interna(palabra):
    for c in palabra[1:]:
        if c.isalpha() and c not in VOCALES:
            return "X" if c == "Ñ" else c
    return "X"


def digito_verificador(base):
    suma = sum(ALFABETO_CURP.index(c) * (18 - i) for i, c in enumerate(base))
    return str((10 - suma % 10) % 10)


def generar_curp(nombre, paterno, materno, fecha, sexo, estado):
    nombre = limpiar(nombre)
    paterno = limpiar(paterno)
    materno = limpiar(materno)
    if not nombre or not paterno:
        raise ValueError("Escribe un nombre y un primer apellido válidos")

    ap = palabra_significativa(paterno)
    am = palabra_significativa(materno) if materno else ""
    nom = nombre_significativo(nombre)

    clave = (ap[0] + vocal_interna(ap) + (am[0] if am else "X") + nom[0]).replace("Ñ", "X")
    if clave in PALABRAS_INCONVENIENTES:
        clave = clave[0] + "X" + clave[2:]

    consonantes = consonante_interna(ap) + (consonante_interna(am) if am else "X") + consonante_interna(nom)
    diferenciador = "0" if fecha.year < 2000 else "A"

    base = clave + fecha.strftime("%y%m%d") + sexo + estado + consonantes + diferenciador
    return base + digito_verificador(base)


class AppCurp:
    def __init__(self, root):
        self.root = root
        root.title("Generador de CURP")
        root.configure(bg=FONDO)
        root.resizable(False, False)
        self.estilos()

        self.nombre = tk.StringVar()
        self.paterno = tk.StringVar()
        self.materno = tk.StringVar()
        self.dia = tk.StringVar()
        self.mes = tk.StringVar()
        self.anio = tk.StringVar()
        self.sexo = tk.StringVar()
        self.estado = tk.StringVar()
        self.curp_actual = ""

        marco = ttk.Frame(root, style="Panel.TFrame", padding=26)
        marco.pack(padx=22, pady=22)

        ttk.Label(marco, text="Generador de CURP", style="Titulo.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(marco, text="Escribe tus datos como aparecen en tu acta de nacimiento",
                  style="Sub.TLabel").grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 18))

        self.campo(marco, 2, "Nombre(s)", ttk.Entry(marco, textvariable=self.nombre, width=36))
        self.campo(marco, 3, "Primer apellido", ttk.Entry(marco, textvariable=self.paterno, width=36))
        self.campo(marco, 4, "Segundo apellido (opcional)", ttk.Entry(marco, textvariable=self.materno, width=36))

        fecha = ttk.Frame(marco, style="Panel.TFrame")
        ttk.Combobox(fecha, textvariable=self.dia, width=4, state="readonly",
                     values=[str(d) for d in range(1, 32)]).pack(side="left")
        ttk.Combobox(fecha, textvariable=self.mes, width=12, state="readonly",
                     values=MESES).pack(side="left", padx=6)
        ttk.Combobox(fecha, textvariable=self.anio, width=6, state="readonly",
                     values=[str(a) for a in range(date.today().year, 1899, -1)]).pack(side="left")
        self.campo(marco, 5, "Fecha de nacimiento", fecha)

        sexo = ttk.Frame(marco, style="Panel.TFrame")
        ttk.Radiobutton(sexo, text="Hombre", variable=self.sexo, value="H").pack(side="left", padx=(0, 16))
        ttk.Radiobutton(sexo, text="Mujer", variable=self.sexo, value="M").pack(side="left")
        self.campo(marco, 6, "Sexo", sexo)

        self.campo(marco, 7, "Entidad de nacimiento",
                   ttk.Combobox(marco, textvariable=self.estado, width=33,
                                state="readonly", values=list(ESTADOS)))

        botones = ttk.Frame(marco, style="Panel.TFrame")
        ttk.Button(botones, text="Generar CURP", style="Accion.TButton",
                   command=self.generar).pack(side="left", padx=(0, 10))
        ttk.Button(botones, text="Limpiar", style="Sec.TButton",
                   command=self.limpiar_todo).pack(side="left")
        botones.grid(row=8, column=0, columnspan=2, pady=(18, 0), sticky="w")

        self.resultado = tk.Label(marco, text="- - - - - - - - - - - - - - - - - -",
                                  font=("Consolas", 20, "bold"), bg=FONDO, fg=TEXTO,
                                  padx=16, pady=14)
        self.resultado.grid(row=9, column=0, columnspan=2, sticky="ew", pady=(18, 6))

        self.mensaje = tk.Label(marco, text="", font=("Segoe UI", 10), bg=PANEL, fg=ERROR)
        self.mensaje.grid(row=10, column=0, columnspan=2, sticky="w")

        self.boton_copiar = ttk.Button(marco, text="Copiar CURP", style="Sec.TButton",
                                       command=self.copiar)
        self.boton_copiar.grid(row=11, column=0, columnspan=2, sticky="w", pady=(6, 0))

        tk.Label(marco, font=("Segoe UI", 9), bg=PANEL, fg="#9399b2", justify="left",
                 wraplength=470,
                 text="El carácter 17 lo asigna RENAPO para evitar duplicados; aquí se usa 0 "
                      "(nacidos antes de 2000) o A (2000 en adelante). Para trámites oficiales "
                      "consulta tu CURP en gob.mx/curp."
                 ).grid(row=12, column=0, columnspan=2, sticky="w", pady=(14, 0))

        root.bind("<Return>", lambda e: self.generar())

    def estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Panel.TFrame", background=PANEL)
        estilo.configure("TLabel", background=PANEL, foreground=TEXTO, font=("Segoe UI", 10))
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 20, "bold"), foreground=ACENTO)
        estilo.configure("Sub.TLabel", foreground="#9399b2")
        estilo.configure("TEntry", fieldbackground=FONDO, foreground=TEXTO,
                         insertcolor=TEXTO, bordercolor=FONDO, padding=6)
        estilo.configure("TCombobox", fieldbackground=FONDO, background=FONDO,
                         foreground=TEXTO, arrowcolor=TEXTO, bordercolor=FONDO, padding=4)
        estilo.map("TCombobox", fieldbackground=[("readonly", FONDO)],
                   foreground=[("readonly", TEXTO)],
                   selectbackground=[("readonly", FONDO)],
                   selectforeground=[("readonly", TEXTO)])
        estilo.configure("TRadiobutton", background=PANEL, foreground=TEXTO, font=("Segoe UI", 10))
        estilo.map("TRadiobutton", background=[("active", PANEL)])
        estilo.configure("Accion.TButton", background=ACENTO, foreground=FONDO,
                         font=("Segoe UI", 10, "bold"), padding=9, borderwidth=0)
        estilo.map("Accion.TButton", background=[("active", "#b4befe")])
        estilo.configure("Sec.TButton", background=FONDO, foreground=TEXTO,
                         font=("Segoe UI", 10), padding=9, borderwidth=0)
        estilo.map("Sec.TButton", background=[("active", "#313244")])
        self.root.option_add("*TCombobox*Listbox.background", FONDO)
        self.root.option_add("*TCombobox*Listbox.foreground", TEXTO)
        self.root.option_add("*TCombobox*Listbox.selectBackground", ACENTO)
        self.root.option_add("*TCombobox*Listbox.selectForeground", FONDO)

    def campo(self, marco, fila, texto, widget):
        ttk.Label(marco, text=texto).grid(row=fila, column=0, sticky="w", pady=7, padx=(0, 16))
        widget.grid(row=fila, column=1, sticky="w", pady=7)

    def error(self, texto):
        self.mensaje.config(text=texto, fg=ERROR)

    def generar(self):
        try:
            fecha = date(int(self.anio.get()),
                         MESES.index(self.mes.get()) + 1,
                         int(self.dia.get()))
        except ValueError:
            return self.error("Revisa la fecha de nacimiento")
        if fecha > date.today():
            return self.error("La fecha de nacimiento no puede ser futura")
        if not self.sexo.get():
            return self.error("Selecciona el sexo")
        if not self.estado.get():
            return self.error("Selecciona la entidad de nacimiento")

        try:
            curp = generar_curp(self.nombre.get(), self.paterno.get(), self.materno.get(),
                                fecha, self.sexo.get(), ESTADOS[self.estado.get()])
        except ValueError as e:
            return self.error(str(e))

        self.curp_actual = curp
        self.resultado.config(text=curp, fg=EXITO)
        self.mensaje.config(text="")

    def copiar(self):
        if not self.curp_actual:
            return self.error("Primero genera una CURP")
        self.root.clipboard_clear()
        self.root.clipboard_append(self.curp_actual)
        self.mensaje.config(text="CURP copiada al portapapeles", fg=EXITO)

    def limpiar_todo(self):
        for var in (self.nombre, self.paterno, self.materno, self.dia,
                    self.mes, self.anio, self.sexo, self.estado):
            var.set("")
        self.curp_actual = ""
        self.resultado.config(text="- - - - - - - - - - - - - - - - - -", fg=TEXTO)
        self.mensaje.config(text="")


if __name__ == "__main__":
    ventana = tk.Tk()
    AppCurp(ventana)
    ventana.mainloop()
