from pyfirmata2 import Arduino
import time

board = Arduino("COM7")
print("Connected")

led = board.get_pin("d:13:o")   # digital pin 13, output  (板载 LED)
pwm = board.get_pin("d:9:p")    # digital pin 9, PWM
a0  = board.get_pin("a:0:i")    # analog pin A0, input

board.samplingOn(200)  # 模拟输入采样间隔 ms

try:
    # 1. 板载 LED 闪 5 次
    for _ in range(5):
        led.write(1); time.sleep(0.3)
        led.write(0); time.sleep(0.3)

    # 2. pin 9 PWM 渐亮渐灭
    for v in range(0, 101, 5):
        pwm.write(v / 100); time.sleep(0.03)
    for v in range(100, -1, -5):
        pwm.write(v / 100); time.sleep(0.03)

    # 3. 读 A0 电压 5 次
    for _ in range(5):
        val = a0.read()
        print(f"A0 = {val}")
        time.sleep(0.5)

finally:
    board.exit()
    print("Disconnected")
