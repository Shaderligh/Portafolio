
label prologue:

    scene black

    "China Imperial."

    "Una noche tranquila en el palacio imperial..."

    "Las campanas del palacio suenan anunciando una tragedia."

    "El emperador ha muerto."

    "Nadie sabe exactamente qué ocurrió."

    "La noticia debe mantenerse en secreto para evitar el caos."

    "Tú, [player_name], has llegado al palacio en el peor momento posible."

    scene black

    e "El emperador ha fallecido."

    e "No podemos permitir que esta noticia salga de estas paredes."

    c "La corte necesita respuestas, Majestad."

    e "Entonces encontraremos al responsable."

    "Al salir del salón imperial, encuentras a dos hombres."

    "Uno lleva las ropas de un médico imperial."

    "El otro sonríe como si nada hubiera ocurrido."

    menu:

        "¿A quién decides acercarte?"

        "Wen Yan, el médico imperial":
            jump wen_yan_route

        "Gu Xiyan, el bufón":
            jump gu_xiyan_route
