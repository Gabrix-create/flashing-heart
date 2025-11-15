def on_forever():
    music.play(music.string_playable("- - - - - - - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    led.plot(2, 4)
    basic.show_string("ga_brix.s!")
basic.forever(on_forever)
