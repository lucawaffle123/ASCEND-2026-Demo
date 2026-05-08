from XRPLib.defaults import *
import time

"""
ASCEND Robotics 2026
LED + servo wearable demo
"""

p2 = Pin(2, Pin.OUT)
p3 = Pin(3, Pin.OUT)
p4 = Pin(4, Pin.OUT)
p5 = Pin(5, Pin.OUT)
p6 = Pin(6, Pin.OUT)
p7 = Pin(7, Pin.OUT)
p8 = Pin(8, Pin.OUT)
p9 = Pin(9, Pin.OUT)
p10 = Pin(10, Pin.OUT)
p11 = Pin(11, Pin.OUT)

p2.value(0)
p3.value(0)
p4.value(0)
p5.value(0)
p6.value(0)
p7.value(0)
p8.value(0)
p9.value(0)
p10.value(0)
p11.value(0)

servo = Servo(6)
servo.set_angle(0)

while True:
    # 2 off, 4 on
    p2.value(0)
    p4.value(1)
    servo.set_angle(18)
    time.sleep(0.125)
    servo.set_angle(36)
    time.sleep(0.125)
    
    
    # 3 off, 5 on
    p3.value(0)
    p5.value(1)
    servo.set_angle(54)
    time.sleep(0.125)
    servo.set_angle(72)
    time.sleep(0.125)
    
    # 4 off, 6 on
    p4.value(0)
    p6.value(1)
    servo.set_angle(90)
    time.sleep(0.125)
    servo.set_angle(108)
    time.sleep(0.125)
    
    # 5 off, 7 on
    p5.value(0)
    p7.value(1)
    servo.set_angle(126)
    time.sleep(0.125)
    servo.set_angle(144)
    time.sleep(0.125)
    
    # 6 off, 8 on
    p6.value(0)
    p8.value(1)
    servo.set_angle(162)
    time.sleep(0.125)
    servo.set_angle(180)
    time.sleep(0.125)
    
    # 7 off, 9 on
    p7.value(0)
    p9.value(1)
    servo.set_angle(162)
    time.sleep(0.125)
    servo.set_angle(144)
    time.sleep(0.125)
    
    # 8 off, 10 on
    p8.value(0)
    p10.value(1)
    servo.set_angle(126)
    time.sleep(0.125)
    servo.set_angle(108)
    time.sleep(0.125)
    
    # 9 off, 11 on
    p9.value(0)
    p11.value(1)
    servo.set_angle(90)
    time.sleep(0.125)
    servo.set_angle(72)
    time.sleep(0.125)
    
    # 10 off, 2 on
    p10.value(0)
    p2.value(1)
    servo.set_angle(54)
    time.sleep(0.125)
    servo.set_angle(36)
    time.sleep(0.125)
    
    # 11 off, 3 on
    p11.value(0)
    p3.value(1)
    servo.set_angle(18)
    time.sleep(0.125)
    servo.set_angle(0)
    time.sleep(0.125)
    
    