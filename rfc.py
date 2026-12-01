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

TABLA_NOMBRE = {" ": 0, "&": 10, "Ñ": 40}
for i, letra in enumerate("ABCDEFGHI"):
    TABLA_NOMBRE[letra] = 11 + i
for i, letra in enumerate("JKLMNOPQR"):
    TABLA_NOMBRE[letra] = 21 + i
for i, letra in enumerate("STUVWXYZ"):
    TABLA_NOMBRE[letra] = 32 + i

CARACTERES_HOMOCLAVE = "123456789ABCDEFGHIJKLMNPQRSTUVWXYZ"
TABLA_VERIFICADOR = "0123456789ABCDEFGHIJKLMN&OPQRSTUVWXYZ Ñ"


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


def calcular_homoclave(nombre_completo):
    cadena = "0" + "".join(f"{TABLA_NOMBRE[c]:02d}" for c in nombre_completo)
    suma = sum(int(cadena[i:i + 2]) * int(cadena[i + 1]) for i in range(len(cadena) - 1))
    cociente, resto = divmod(suma % 1000, 34)
    return CARACTERES_HOMOCLAVE[cociente] + CARACTERES_HOMOCLAVE[resto]


def digito_verificador(base):
    suma = sum(TABLA_VERIFICADOR.index(c) * (13 - i) for i, c in enumerate(base))
    valor = 11 - suma % 11
    if valor == 11:
        return "0"
    if valor == 10:
        return "A"
    return str(valor)


def generar_rfc(nombre, paterno, materno, fecha):
    nombre = limpiar(nombre)
    paterno = limpiar(paterno)
    materno = limpiar(materno)
    if not nombre or not paterno:
        raise ValueError("Escribe un nombre y un primer apellido válidos")

    ap = palabra_significativa(paterno)
    am = palabra_significativa(materno) if materno else ""
    nom = nombre_significativo(nombre)

    if am:
        letras = ap[0] + vocal_interna(ap) + am[0] + nom[0]
    else:
        letras = ap[:2].ljust(2, "X") + nom[:2].ljust(2, "X")
    if letras in PALABRAS_INCONVENIENTES:
        letras = letras[:3] + "X"

    fecha_txt = fecha.strftime("%y%m%d")
    nombre_completo = " ".join(p for p in (paterno, materno, nombre) if p)
    homoclave = calcular_homoclave(nombre_completo)

    base = letras + fecha_txt + homoclave
    verificador = digito_verificador(base)
    return base + verificador, letras, fecha_txt, homoclave + verificador


class AppRfc:
    def __init__(self, root):
        self.root = root
        root.title("Generador de RFC")
        root.configure(bg=FONDO)
        root.resizable(False, False)
        self.estilos()

        self.nombre = tk.StringVar()
        self.paterno = tk.StringVar()
        self.materno = tk.StringVar()
        self.dia = tk.StringVar()
        self.mes = tk.StringVar()
        self.anio = tk.StringVar()
        self.rfc_actual = ""

        marco = ttk.Frame(root, style="Panel.TFrame", padding=26)
        marco.pack(padx=22, pady=22)

        ttk.Label(marco, text="Generador de RFC", style="Titulo.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w")
        ttk.Label(marco, text="Persona física · escribe tus datos como aparecen en tu acta de nacimiento",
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

        botones = ttk.Frame(marco, style="Panel.TFrame")
        ttk.Button(botones, text="Generar RFC", style="Accion.TButton",
                   command=self.generar).pack(side="left", padx=(0, 10))
        ttk.Button(botones, text="Limpiar", style="Sec.TButton",
                   command=self.limpiar_todo).pack(side="left")
        botones.grid(row=6, column=0, columnspan=2, pady=(18, 0), sticky="w")

        self.resultado = tk.Label(marco, text="- - - - - - - - - - - - -",
                                  font=("Consolas", 22, "bold"), bg=FONDO, fg=TEXTO,
                                  padx=16, pady=14)
        self.resultado.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(18, 6))

        self.desglose = tk.Label(marco, text="", font=("Segoe UI", 10), bg=PANEL, fg="#9399b2")
        self.desglose.grid(row=8, column=0, columnspan=2, sticky="w")

        self.mensaje = tk.Label(marco, text="", font=("Segoe UI", 10), bg=PANEL, fg=ERROR)
        self.mensaje.grid(row=9, column=0, columnspan=2, sticky="w")

        ttk.Button(marco, text="Copiar RFC", style="Sec.TButton",
                   command=self.copiar).grid(row=10, column=0, columnspan=2, sticky="w", pady=(6, 0))

        tk.Label(marco, font=("Segoe UI", 9), bg=PANEL, fg="#9399b2", justify="left",
                 wraplength=470,
                 text="La homoclave se calcula con el algoritmo público del SAT, pero la oficial "
                      "la asigna el SAT y puede variar si hay homónimos. Para trámites oficiales "
                      "verifica tu RFC en tu Constancia de Situación Fiscal."
                 ).grid(row=11, column=0, columnspan=2, sticky="w", pady=(14, 0))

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

        try:
            rfc, letras, fecha_txt, homoclave = generar_rfc(
                self.nombre.get(), self.paterno.get(), self.materno.get(), fecha)
        except ValueError as e:
            return self.error(str(e))

        self.rfc_actual = rfc
        self.resultado.config(text=rfc, fg=EXITO)
        self.desglose.config(text=f"Letras: {letras}   ·   Fecha: {fecha_txt}   ·   Homoclave: {homoclave}")
        self.mensaje.config(text="")

    def copiar(self):
        if not self.rfc_actual:
            return self.error("Primero genera un RFC")
        self.root.clipboard_clear()
        self.root.clipboard_append(self.rfc_actual)
        self.mensaje.config(text="RFC copiado al portapapeles", fg=EXITO)

    def limpiar_todo(self):
        for var in (self.nombre, self.paterno, self.materno, self.dia, self.mes, self.anio):
            var.set("")
        self.rfc_actual = ""
        self.resultado.config(text="- - - - - - - - - - - - -", fg=TEXTO)
        self.desglose.config(text="")
        self.mensaje.config(text="")


if __name__ == "__main__":
    ventana = tk.Tk()
    AppRfc(ventana)
    ventana.mainloop()
