
label wen_yan_route:

    scene black

    "Has decidido investigar al médico imperial."

    w "¿Necesitas algo?"

    w "No es un buen momento para visitas."

    menu:

        "¿Qué le respondes?"

        "Quiero ayudarte a descubrir la verdad.":
            $ wenyan_affinity += 1
            $ wenyan_evidence += 1

        "¿Qué hiciste la noche de la muerte del emperador?":
            $ wenyan_evidence += 1

        "No confío en ti.":
            pass

    w "Veo que eres una persona bastante curiosa."

    "Wen Yan guarda silencio durante unos segundos."

    w "Hay algo que debes saber..."

    menu:

        "¿Cómo reaccionas?"

        "Puedes confiar en mí.":
            $ wenyan_affinity += 1
            $ wenyan_evidence += 1

        "Primero dime qué sabes.":
            $ wenyan_evidence += 1

        "Prefiero investigar por mi cuenta.":
            pass

    "La investigación continúa..."

    if wenyan_affinity >= 2 and wenyan_evidence >= 2:

        jump wenyan_good

    elif wenyan_evidence >= 1:

        jump wenyan_normal

    else:

        jump wenyan_bad
