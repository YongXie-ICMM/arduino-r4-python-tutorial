"""
Arduino R4 WiFi 交互式控制 (基于 Telemetrix)
前提:
  1. Arduino IDE 已上传 Telemetrix4UnoR4 库的示例固件
  2. pip install telemetrix-uno-r4
"""
from telemetrix_uno_r4.wifi.telemetrix_uno_r4_wifi import telemetrix_uno_r4_wifi
import time

PORT = "COM7"


def main():
    # transport_type: 0=WiFi, 1=USBSerial, 2=BLE
    board = telemetrix_uno_r4_wifi.TelemetrixUnoR4WiFi(
        com_port=PORT, transport_type=1
    )
    print(f"已连接 {PORT}")
    print("命令:")
    print("  on <pin>              数字高电平")
    print("  off <pin>             数字低电平")
    print("  pwm <pin> <0-255>     PWM 输出")
    print("  read <pin>            读数字引脚 (需先 setup)")
    print("  aread <pin>           读模拟引脚 A0-A5")
    print("  blink <pin> <次数>    闪烁")
    print("  q                     退出\n")

    configured_out = set()
    analog_values = {}

    def ensure_output(p):
        if p not in configured_out:
            board.set_pin_mode_digital_output(p)
            configured_out.add(p)

    def analog_cb(data):
        # data = [pin_mode, pin, value, timestamp]
        analog_values[data[1]] = data[2]

    try:
        while True:
            line = input(">>> ").strip().lower()
            if not line:
                continue
            parts = line.split()
            cmd = parts[0]

            try:
                if cmd == "q":
                    break
                elif cmd == "on" and len(parts) == 2:
                    p = int(parts[1]); ensure_output(p)
                    board.digital_write(p, 1)
                elif cmd == "off" and len(parts) == 2:
                    p = int(parts[1]); ensure_output(p)
                    board.digital_write(p, 0)
                elif cmd == "pwm" and len(parts) == 3:
                    p = int(parts[1]); v = int(parts[2])
                    board.set_pin_mode_analog_output(p)
                    board.analog_write(p, v)
                elif cmd == "aread" and len(parts) == 2:
                    p = int(parts[1])
                    board.set_pin_mode_analog_input(p, callback=analog_cb)
                    time.sleep(0.3)
                    print(f"A{p} = {analog_values.get(p, 'N/A')}")
                elif cmd == "blink" and len(parts) == 3:
                    p = int(parts[1]); n = int(parts[2]); ensure_output(p)
                    for _ in range(n):
                        board.digital_write(p, 1); time.sleep(0.25)
                        board.digital_write(p, 0); time.sleep(0.25)
                else:
                    print("格式错误, 例: on 13 / pwm 9 128 / aread 0 / blink 13 5")
            except Exception as e:
                print(f"错误: {e}")
    finally:
        board.shutdown()
        print("已断开")


if __name__ == "__main__":
    main()
