def on_button_pressed_a():
    global Spell
    Spell = ""
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    radio.send_string(Spell)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    basic.show_string(Spell)
input.on_button_pressed(Button.B, on_button_pressed_b)

Spell = ""
Spell = ""
radio.set_group(1)

def on_forever():
    global Spell
    if ml.is_detected(ml.event.hold):
        basic.show_icon(IconNames.HOUSE)
    if ml.is_detected(ml.event.lift):
        basic.show_icon(IconNames.DUCK)
        Spell = "" + Spell + "lift"
        music._play_default_background(music.built_in_playable_melody(Melodies.DADADADUM),
            music.PlaybackMode.IN_BACKGROUND)
        basic.pause(500)
    if ml.is_detected(ml.event.flip):
        basic.show_icon(IconNames.TORTOISE)
        Spell = "" + Spell + "flip"
        music._play_default_background(music.built_in_playable_melody(Melodies.PUNCHLINE),
            music.PlaybackMode.IN_BACKGROUND)
        basic.pause(500)
basic.forever(on_forever)
