#!/usr/bin/env python3
#coding:utf-8
from pynput import keyboard
import pigpio

class RadioControlCar():
    def on_press (self, key):
        try:
            if(str(key).count("'") > 0 ):
                stkey = str(key).split("'")[1]
            else:
                stkey = str(key)
        
        except AttributeError:
            if(str(key).count("'") > 0 ):
                stkey = str(key).split("'")[1]
            else:
                stkey = str(key)

        if(stkey == "Key.up"): # 上
            self.gpio.write(self.leftGPIO1, 1)
            self.gpio.write(self.leftGPIO2, 0)
            self.gpio.write(self.rightGPIO1, 1)
            self.gpio.write(self.rightGPIO2, 0)

            self.gpio.write(self.leftLED, 1)
            self.gpio.write(self.rightLED, 1)

        elif(stkey == "Key.down"):# 下
            self.gpio.write(self.leftGPIO1, 0)
            self.gpio.write(self.leftGPIO2, 1)
            self.gpio.write(self.rightGPIO1, 0)
            self.gpio.write(self.rightGPIO2, 1)
            self.gpio.write(self.leftLED, 0)
            self.gpio.write(self.rightLED, 0)

        elif(stkey == "Key.right"): # 右
            self.gpio.write(self.leftGPIO1, 0)
            self.gpio.write(self.leftGPIO2, 1)
            self.gpio.write(self.rightGPIO1, 1)
            self.gpio.write(self.rightGPIO2, 0)
            self.gpio.write(self.leftLED, 0)
            self.gpio.write(self.rightLED, 1)

        
        elif(stkey == "Key.left"): # 左
            self.gpio.write(self.leftGPIO1, 1)
            self.gpio.write(self.leftGPIO2, 0)
            self.gpio.write(self.rightGPIO1, 0)
            self.gpio.write(self.rightGPIO2, 1)
            self.gpio.write(self.leftLED, 1)
            self.gpio.write(self.rightLED, 0)


    def on_release(self, key): # stop
        self.gpio.write(self.leftGPIO1, 0)
        self.gpio.write(self.leftGPIO2, 0)
        self.gpio.write(self.rightGPIO1, 0)
        self.gpio.write(self.rightGPIO2, 0)
        self.gpio.write(self.leftLED, 0)
        self.gpio.write(self.rightLED, 0)


    def __init__(self):
        self.leftGPIO1 = 24
        self.leftGPIO2 = 18
        self.rightGPIO1 = 4
        self.rightGPIO2 = 23
        self.leftLED = 20
        self.rightLED = 21
        self.gpio = pigpio.pi() #self.gpioにアクセスするためのインスタンスを作成します

        self.gpio.set_mode(self.leftGPIO1, pigpio.OUTPUT)
        self.gpio.set_mode(self.leftGPIO2, pigpio.OUTPUT)
        self.gpio.set_mode(self.rightGPIO1, pigpio.OUTPUT)
        self.gpio.set_mode(self.rightGPIO2, pigpio.OUTPUT)
        with keyboard.Listener(on_press = self.on_press,on_release = self.on_release) as listener:
            listener.join()
        self.gpio.stop()
            
if __name__ == "__main__":
    RadioControlCar()