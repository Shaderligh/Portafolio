screen main_menu():
    tag menu
    add Solid("#211a2d")
    vbox:
        xalign 0.5
        yalign 0.46
        spacing 20
        text "TIANTANG YU FOU" size 52 color "#efce8c" xalign 0.5
        text "Un misterio en la corte imperial" size 24 color "#f5f0e8" xalign 0.5
        textbutton "Comenzar" action Start() xalign 0.5
        textbutton "Salir" action Quit(confirm=True) xalign 0.5


screen say(who, what):

    modal True
    zorder 100

    window:
        id "window"
        xfill True
        yalign 1.0
        padding (32, 24)
        background "#11151de8"

        vbox:
            spacing 8

            if who is not None:
                text who:
                    id "who"
                    size 23
                    color "#efce8c"

            text what:
                id "what"
                size 25
                color "#f5f0e8"

    key "dismiss" action Return()

screen choice(items):
    modal True
    zorder 100
    vbox:
        xalign 0.5
        yalign 0.72
        spacing 12
        for item in items:
            textbutton item.caption action item.action xalign 0.5

screen input(prompt):
    modal True
    zorder 100
    window:
        xalign 0.5
        yalign 0.5
        padding (28, 24)
        background "#17151df2"
        vbox:
            spacing 14
            text prompt size 24 color "#f5f0e8"
            input id "input" length 20

screen clue_note(title, message):
    zorder 100
    frame:
        xalign 0.5
        yalign 0.14
        xmaximum 760
        padding (28, 20)
        background "#17151df2"
        vbox:
            spacing 8
            text title size 28 color "#efce8c" xalign 0.5
            text message size 20 color "#f5f0e8" xalign 0.5 text_align 0.5
