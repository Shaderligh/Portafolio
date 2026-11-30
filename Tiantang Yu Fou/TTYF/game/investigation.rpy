label record_clue(clue_title, clue_text):
    show screen clue_note(clue_title, clue_text)
    pause 1.5
    hide screen clue_note
    $ route_clues += 1
    return