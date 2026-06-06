from microbit import *
import random
import music
display.scroll("Welcome")
def butterfly(wait_time):
    display.show(Image.BUTTERFLY)
    sleep(wait_time)
    display.show(Image('00000:'
                       '00900:'
                       '00900:'
                       '00900:'
                       '00000'))
    sleep(wait_time)
    display.show(Image.BUTTERFLY)
    sleep(wait_time)
    display.show(Image('00000:'
                       '00900:'
                       '00900:'
                       '00900:'
                       '00000'))
    sleep(wait_time)    
while True:
    if button_a.was_pressed():
        display.scroll("Welcome")
    if accelerometer.was_gesture('shake'):
        dice = random.randint(1,6)
        butterfly(500)
        display.scroll(dice)
        sleep(1000)
        if dice == 1:
            display.show(Image('00000:'
                               '00000:'
                               '00900:'
                               '00000:'
                               '00000'))
        elif dice == 2:
            display.show(Image('90000:'
                               '00000:'
                               '00000:'
                               '00000:'
                               '00009'))
        elif dice == 3:    
            display.show(Image('90000:'
                               '09000:'
                               '00900:'
                               '00090:'
                               '00009'))
        elif dice == 4:    
            display.show(Image('00000:'
                               '09090:'
                               '00000:'
                               '09090:'
                               '00000'))
        elif dice == 5:
            display.show(Image('00000:'
                               '09090:'
                               '00900:'
                               '09090:'
                               '00000'))
        else:    
            display.show(Image('00000:'
                               '09090:'
                               '09090:'
                               '09090:'
                               '00000'))
        butterfly(100)
        music.play(music.PYTHON)
        sleep(1000)    