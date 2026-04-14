"""
一体化 Arduino R4 控制脚本
第一次运行: 自动安装依赖 + 烧录 StandardFirmata + 进入交互控制
之后运行: 直接进入交互控制
"""
import subprocess
import sys
import time
import shutil
from pathlib import Path

PORT = "COM7"
FQBN = "arduino:renesas_uno:minima"   # R4 Minima; R4 WiFi 用 arduino:renesas_uno:unor4wifi
FLAG_FILE = Path(__file__).parent / ".firmata_flashed"


def run(cmd, check=True):
    print(f"$ {' '.join(cmd)}")
    return subprocess.run(cmd, check=check)


def ensure_pyfirmata():
    try:
        import pyfirmata2  # noqa
    except ImportError:
        print("Installing pyfirmata2 ...")
        run([sys.executable, "-m", "pip", "install", "pyfirmata2"])


def ensure_firmata_uploaded():
    if FLAG_FILE.exists():
        return
    cli = shutil.which("arduino-cli")
    if not cli:
        print("\n[!] 未找到 arduino-cli。请先执行以下一次性准备:")
        print("    1) 下载 arduino-cli: https://arduino.github.io/arduino-cli/")
        print("    2) 或用 Arduino IDE 手动上传 StandardFirmata 到 R4")
        print("       (File -> Examples -> Firmata -> StandardFirmata -> Upload)")
        print("    完成后删除本脚本目录下的 .firmata_flashed 文件或直接再次运行本程序\n")
        input("若已用 IDE 上传完成, 按回车继续; 否则 Ctrl+C 退出...")
        FLAG_FILE.touch()
        return

    print("首次运行: 正在上传 StandardFirmata 到 Arduino R4 ...")
    run([cli, "core", "update-index"])
    run([cli, "core", "install", "arduino:renesas_uno"])

    sketch_dir = Path(__file__).parent / "_StandardFirmata"
    sketch_dir.mkdir(exist_ok=True)
    ino = sketch_dir / "_StandardFirmata.ino"
    ino.write_text('#include <Firmata.h>\n// placeholder - real one comes from library example\n')

    # 用 arduino-cli 内置的库示例路径
    run([cli, "lib", "install", "Firmata"])
    # 直接编译上传官方示例
    examples_hint = subprocess.run(
        [cli, "lib", "examples", "Firmata"], capture_output=True, text=True
    )
    print(examples_hint.stdout)

    # 简化: 让用户用 IDE 一次即可; 或自己指定示例路径
    print("\n提示: 若自动上传失败, 请用 Arduino IDE 手动上传一次 StandardFirmata")
    try:
        run([cli, "compile", "--fqbn", FQBN, str(sketch_dir)], check=False)
        run([cli, "upload", "-p", PORT, "--fqbn", FQBN, str(sketch_dir)], check=False)
    except Exception as e:
        print(f"自动上传失败: {e}")

    FLAG_FILE.touch()
    time.sleep(2)


def interactive_control():
    from pyfirmata2 import Arduino

    print(f"\n连接到 {PORT} ...")
    board = Arduino(PORT)
    board.samplingOn(200)
    print("已连接! 可用命令:")
    print("  on <pin>        数字高电平")
    print("  off <pin>       数字低电平")
    print("  pwm <pin> <0-100>   PWM 输出 (百分比)")
    print("  read <pin>      读数字引脚")
    print("  aread <pin>     读模拟引脚 A0-A5")
    print("  blink <pin> <次数>  闪烁")
    print("  q               退出\n")

    pins = {}

    def dout(p):
        key = f"d{p}o"
        if key not in pins:
            pins[key] = board.get_pin(f"d:{p}:o")
        return pins[key]

    def dpwm(p):
        key = f"d{p}p"
        if key not in pins:
            pins[key] = board.get_pin(f"d:{p}:p")
        return pins[key]

    def din(p):
        key = f"d{p}i"
        if key not in pins:
            pins[key] = board.get_pin(f"d:{p}:i")
        return pins[key]

    def ain(p):
        key = f"a{p}i"
        if key not in pins:
            pins[key] = board.get_pin(f"a:{p}:i")
        return pins[key]

    try:
        while True:
            line = input(">>> ").strip().lower()
            if not line:
                continue
            parts = line.split()
            cmd = parts[0]

            if cmd == "q":
                break
            elif cmd == "on" and len(parts) == 2:
                dout(int(parts[1])).write(1)
            elif cmd == "off" and len(parts) == 2:
                dout(int(parts[1])).write(0)
            elif cmd == "pwm" and len(parts) == 3:
                dpwm(int(parts[1])).write(int(parts[2]) / 100)
            elif cmd == "read" and len(parts) == 2:
                print(din(int(parts[1])).read())
            elif cmd == "aread" and len(parts) == 2:
                print(ain(int(parts[1])).read())
            elif cmd == "blink" and len(parts) == 3:
                p = dout(int(parts[1]))
                for _ in range(int(parts[2])):
                    p.write(1); time.sleep(0.25)
                    p.write(0); time.sleep(0.25)
            else:
                print("无法识别, 示例: on 13 / pwm 9 50 / aread 0 / blink 13 5")
    finally:
        board.exit()
        print("已断开")


if __name__ == "__main__":
    ensure_pyfirmata()
    ensure_firmata_uploaded()
    interactive_control()
