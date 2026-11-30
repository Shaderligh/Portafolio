
# DATOS DEL PROTAGONISTA

default player_name = "Protagonista"
default player_gender = "No especificado"

# PUNTOS DE WEN YAN
default wenyan_affinity = 0
default wenyan_evidence = 0

# PUNTOS DE GU XIYAN
default guxiyan_affinity = 0
default guxiyan_evidence = 0

# PISTAS GENERALES
default clues = []

# CREACION DEL PERSONAJE

label character_creation:

    scene black

    "Antes de comenzar tu historia..."

    $ player_name = renpy.input(
        "¿Cuál es tu nombre?"
    ).strip()

    if player_name == "":
        $ player_name = "Protagonista"

    "Tu nombre será [player_name]."

    menu:
        "Selecciona tu género."

        "Masculino":
            $ player_gender = "Masculino"

        "Femenino":
            $ player_gender = "Femenino"

        "No binario":
            $ player_gender = "No binario"

    "Mucho gusto, [player_name]."

    jump prologue
