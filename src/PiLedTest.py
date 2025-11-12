from hal import hal_input_switch as input
from hal import hal_led as led
from time import sleep
import time

def main():
    input.init()
    led.init()
    startTime = 0
    while (1):
        while (input.read_slide_switch() == 1):
            led.set_output(0,1)
            sleep(0.1)
            led.set_output(0,0)
            sleep(0.1)
            startTime = 0
        if (startTime == 0):
            startTime = time.time()
            elapseTime = 0
            while (elapseTime < 10):
                elapseTime = time.time() - startTime
                led.set_output(0,1)
                sleep(0.05)
                led.set_output(0,0)
                sleep(0.05)
             




if __name__ == "__main__":
    main()