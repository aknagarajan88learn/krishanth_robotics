# Imports go at the top
from microbit import *
import random
import music
time = running_time
pin0.write_digital(0)
pin2.set_pull(pin2.PULL_UP)
# Code in a 'while True:' loop repeats forever
while True:
    if button_a.was_pressed():
        wait = random.randint(3000,7000)
        sleep(wait)
        pin1.write_digital(1)
        led1_time = running_time()
        while True:
            if pin2.read_digital()==0:
                pin0.write_digital(1)
                led2_time = running_time()
                break
        sleep(500)        
        print(led1_time)
        print(led2_time)
        if (led2_time - led1_time) > 500:
            display.show(Image.SAD)
            music.play(music.POWER_DOWN)
            sleep(400)
        else:
            display.show(Image.HAPPY)
            music.play(music.PYTHON) 
            sleep(400)            
        pin0.write_digital(0)
        pin1.write_digital(0)
        print(led1_time)
        print(led2_time)
            

        

        
        