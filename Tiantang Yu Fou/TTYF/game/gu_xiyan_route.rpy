
label gu_xiyan_route:

    scene black

    "Has decidido acercarte al bufón imperial."

    g "Vaya, vaya..."

    g "Una persona nueva en el palacio."

    g "¿También vienes a investigar la muerte del emperador?"

    menu:

        "¿Qué le respondes?"

        "¿Sabes algo sobre lo ocurrido?":
            $ guxiyan_evidence += 1

        "¿Siempre haces bromas en momentos así?":
            $ guxiyan_affinity += 1

        "No tengo tiempo para tus juegos.":
            pass

    g "Qué interesante..."

    g "Quizá pueda contarte algo que escuché aquella noche."

    menu:

        "¿Qué haces?"

        "Me gustaría escucharte.":
            $ guxiyan_affinity += 1
            $ guxiyan_evidence += 1

        "No me gustan los secretos.":
            $ guxiyan_evidence += 1

        "No confío en ti.":
            pass

    "Gu Xiyan sonríe misteriosamente."

    "Parece que sabe mucho más de lo que aparenta."

    if guxiyan_affinity >= 2 and guxiyan_evidence >= 2:

        jump guxiyan_good

    elif guxiyan_evidence >= 1:

        jump guxiyan_normal

    else:

        jump guxiyan_bad
