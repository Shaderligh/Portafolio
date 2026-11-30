label choose_route:
    scene bg palace
    with dissolve

    narrator "¿A quién confiarás tu investigación?"
    menu:
        "Wen Yan, el médico imperial":
            $ selected_route = "wen_yan"
            call wen_yan_route
        "Gu Xiyan, el bufón de la corte":
            $ selected_route = "gu_xiyan"
            call gu_xiyan_route
    return