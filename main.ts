basic.forever(function () {
    music.play(music.stringPlayable("- - - - - - - - ", 120), music.PlaybackMode.UntilDone)
    led.plot(2, 4)
    basic.showString("ga_brix.s!")
})
