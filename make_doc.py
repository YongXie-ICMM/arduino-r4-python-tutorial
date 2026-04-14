"""
生成 Arduino R4 + Python 控制教程 PDF
运行: python make_doc.py  ->  产出 Arduino_R4_Python_Tutorial.pdf
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Preformatted, PageBreak, Table, TableStyle
)

# ---------- 注册中文字体 ----------
FONT_CANDIDATES = [
    ("SimHei", r"C:\Windows\Fonts\simhei.ttf"),
    ("SimSun", r"C:\Windows\Fonts\simsun.ttc"),
    ("MSYaHei", r"C:\Windows\Fonts\msyh.ttc"),
]
CN_FONT = "Helvetica"
for name, path in FONT_CANDIDATES:
    if os.path.exists(path):
        try:
            if path.endswith(".ttc"):
                pdfmetrics.registerFont(TTFont(name, path, subfontIndex=0))
            else:
                pdfmetrics.registerFont(TTFont(name, path))
            CN_FONT = name
            break
        except Exception:
            continue

# ---------- 样式 ----------
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    "TitleCN", parent=styles["Title"], fontName=CN_FONT, fontSize=22,
    leading=28, spaceAfter=18, textColor=colors.HexColor("#0B5394"),
)
h1 = ParagraphStyle(
    "H1CN", parent=styles["Heading1"], fontName=CN_FONT, fontSize=16,
    leading=22, spaceBefore=14, spaceAfter=8,
    textColor=colors.HexColor("#0B5394"),
)
h2 = ParagraphStyle(
    "H2CN", parent=styles["Heading2"], fontName=CN_FONT, fontSize=13,
    leading=18, spaceBefore=10, spaceAfter=6,
    textColor=colors.HexColor("#134F8C"),
)
body = ParagraphStyle(
    "BodyCN", parent=styles["BodyText"], fontName=CN_FONT, fontSize=10.5,
    leading=16, spaceAfter=6,
)
note = ParagraphStyle(
    "Note", parent=body, fontName=CN_FONT, fontSize=10,
    textColor=colors.HexColor("#7A4A00"),
    backColor=colors.HexColor("#FFF6E0"),
    borderPadding=6, leftIndent=4, rightIndent=4, spaceBefore=4, spaceAfter=8,
)
code_style = ParagraphStyle(
    "Code", parent=styles["Code"], fontName="Courier", fontSize=9.5,
    leading=13, leftIndent=8, backColor=colors.HexColor("#F4F4F4"),
    borderPadding=6, spaceAfter=8,
)


def P(text, style=body):
    return Paragraph(text, style)


def code_block(txt):
    return Preformatted(txt, code_style)


# ---------- 文档内容 ----------
story = []

story.append(P("Arduino UNO R4 + Python 控制入门教程", title_style))
story.append(P(
    "本教程帮助学生在 Windows 电脑上用 Python 直接控制 Arduino UNO R4 开发板: "
    "点亮 LED、输出 PWM、读取模拟传感器等, <b>无需编写任何 Arduino 代码</b>。"
    "我们通过烧录一次 Telemetrix 固件, 让板子变成一个 Python 可远程控制的 IO 设备。",
    body,
))

# ============ 1. 准备 ============
story.append(P("一、准备工作", h1))

story.append(P("1.1 硬件清单", h2))
story.append(P(
    "• Arduino UNO R4 Minima 或 UNO R4 WiFi 开发板 × 1<br/>"
    "• USB-C 数据线 × 1 (注意必须是<b>数据线</b>, 不是仅充电线)<br/>"
    "• Windows 电脑一台",
    body,
))

story.append(P("1.2 软件清单", h2))
story.append(P(
    "• <b>Arduino IDE 2.x</b> (官网下载 https://www.arduino.cc/en/software)<br/>"
    "• <b>Python 3.8+</b> (官网 https://www.python.org, 安装时勾选 Add to PATH)",
    body,
))

story.append(P(
    "说明: Arduino IDE 只在<b>第一次烧录固件</b>时用一次, 之后开发全部在 Python 中进行。"
    "本教程以 <b>R4 WiFi</b> 为主示范, Minima 版差异会单独注明。",
    note,
))

# ============ 2. 烧录固件 ============
story.append(P("二、烧录 Telemetrix 固件 (只需一次)", h1))
story.append(P(
    "Telemetrix 是一个开源协议, 把 Arduino 变成 Python 可以直接控制的硬件。"
    "烧一次之后这块板子就永久变成 “Python 遥控板”, 以后开发不用再碰 Arduino IDE。",
    body,
))

story.append(P("2.1 连接开发板", h2))
story.append(P(
    "用 USB-C 线把 R4 连到电脑。打开 Arduino IDE, 菜单: <br/>"
    "<b>Tools → Board → Boards Manager</b>, 搜索 <b>UNO R4</b>, 安装 "
    "<i>Arduino UNO R4 Boards</i>。",
    body,
))
story.append(P(
    "安装完成后: <b>Tools → Board → Arduino UNO R4 Boards → Arduino UNO R4 Minima</b> "
    "(如果是 WiFi 版就选 WiFi), 再 <b>Tools → Port</b> 选中开发板对应的 COM 端口 "
    "(例如本教程假设是 COM7, 实际以你电脑显示为准)。",
    body,
))

story.append(P("2.2 安装 Telemetrix 库", h2))
story.append(P(
    "菜单 <b>Sketch → Include Library → Manage Libraries</b> "
    "(快捷键 Ctrl+Shift+I), 搜索框输入: <b>Telemetrix4UnoR4</b>, "
    "找到 <i>Telemetrix4UnoR4 by Alan Yorinks</i>, 点 <b>Install</b>。"
    "这是一个库, 里面包含了 Minima 和 WiFi 两种板子的多个示例固件。",
    body,
))

story.append(P("2.3 上传正确的示例固件", h2))
story.append(P(
    "这一步最容易踩坑。<b>R4 WiFi 板子下面有三个示例, 对应三种不同的通讯方式:</b>",
    body,
))

tbl_fw = Table([
    ["示例名", "通讯方式", "是否用于本教程"],
    ["Telemetrix4UnoR4WIFI", "WiFi 无线", "否 (需配网)"],
    ["Telemetrix4UnoR4SerialUSB", "USB 串口", "是 ← 选这个"],
    ["Telemetrix4UnoR4BLE", "蓝牙", "否"],
], colWidths=[6*cm, 4*cm, 5*cm])
tbl_fw.setStyle(TableStyle([
    ("FONTNAME", (0,0), (-1,-1), CN_FONT),
    ("FONTSIZE", (0,0), (-1,-1), 9.5),
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0B5394")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.4, colors.grey),
    ("BACKGROUND", (0,2), (-1,2), colors.HexColor("#E6F4EA")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 5),
    ("RIGHTPADDING", (0,0), (-1,-1), 5),
    ("TOPPADDING", (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
]))
story.append(tbl_fw)
story.append(Spacer(1, 0.3*cm))

story.append(P(
    "<b>R4 WiFi 用户:</b> 菜单 <b>File → Examples → Telemetrix4UnoR4 → WIFI → "
    "Telemetrix4UnoR4SerialUSB</b>, 然后 <b>Ctrl+U</b> 上传。",
    body,
))
story.append(P(
    "<b>R4 Minima 用户:</b> 菜单 <b>File → Examples → Telemetrix4UnoR4 → Minima → "
    "Telemetrix4UnoR4Minima</b>, 然后 <b>Ctrl+U</b> 上传。",
    body,
))
story.append(P(
    "等待几十秒, 底部状态栏显示 <b>Done uploading.</b> 即成功。"
    "上传过程中板子上的 TX / RX 灯会快速闪烁, 属正常现象。",
    body,
))
story.append(P(
    "踩坑提醒: 如果 WiFi 板子烧了 Telemetrix4UnoR4WIFI 固件, LED 矩阵会持续显示 "
    "字母 P (Pending, 等待无线连接), Python 用 USB 连接时会报 "
    "<i>Incorrect Arduino ID: []</i>。必须烧 SerialUSB 版本。",
    note,
))
story.append(P(
    "常见错误: 若提示 port busy / access denied, 说明 COM 端口被其他程序占用。"
    "关掉 Python 脚本、串口监视器等再试。",
    note,
))

story.append(P("2.4 关闭 Arduino IDE", h2))
story.append(P("上传成功后关掉 Arduino IDE, 释放 COM 端口, 后续由 Python 接管。", body))

# ============ 3. Python 端 ============
story.append(PageBreak())
story.append(P("三、Python 端安装与运行", h1))

story.append(P("3.1 安装 Python 库", h2))
story.append(P(
    "打开命令行 (PowerShell 或 CMD), 执行 (注意包名是 <b>telemetrix-uno-r4</b>, "
    "不是通用的 telemetrix):", body,
))
story.append(code_block("pip install telemetrix-uno-r4"))
story.append(P(
    "这个 Python 包同时支持 R4 Minima 和 R4 WiFi 两种板子, 但 import 路径和类名不同, "
    "下面的代码给的是 WiFi 版本; Minima 用户请看 3.4 节的说明。",
    body,
))

story.append(P("3.2 获取控制脚本 (R4 WiFi 版)", h2))
story.append(P(
    "把下面这份脚本保存为 <b>telemetrix_control.py</b>。"
    "<b>注意把 PORT 改成你自己电脑上的端口号</b> (例如 COM3 / COM5 / COM7)。",
    body,
))
story.append(code_block('''from telemetrix_uno_r4.wifi.telemetrix_uno_r4_wifi import telemetrix_uno_r4_wifi
import time

PORT = "COM7"   # <-- 改成你的端口

def main():
    # transport_type: 0=WiFi, 1=USBSerial, 2=BLE
    # 必须显式传 1, 否则 WiFi 类默认走 WiFi 会报错
    board = telemetrix_uno_r4_wifi.TelemetrixUnoR4WiFi(
        com_port=PORT, transport_type=1
    )
    print(f"Connected {PORT}")

    configured = set()
    analog_values = {}

    def ensure_output(p):
        if p not in configured:
            board.set_pin_mode_digital_output(p)
            configured.add(p)

    def analog_cb(data):
        analog_values[data[1]] = data[2]

    print("命令: on <pin> / off <pin> / pwm <pin> <0-255>")
    print("      aread <pin> / blink <pin> <次数> / q")
    try:
        while True:
            parts = input(">>> ").strip().lower().split()
            if not parts: continue
            cmd = parts[0]
            if cmd == "q": break
            elif cmd == "on":
                p = int(parts[1]); ensure_output(p)
                board.digital_write(p, 1)
            elif cmd == "off":
                p = int(parts[1]); ensure_output(p)
                board.digital_write(p, 0)
            elif cmd == "pwm":
                p, v = int(parts[1]), int(parts[2])
                board.set_pin_mode_analog_output(p)
                board.analog_write(p, v)
            elif cmd == "aread":
                p = int(parts[1])
                board.set_pin_mode_analog_input(p, callback=analog_cb)
                time.sleep(0.3)
                print(f"A{p} = {analog_values.get(p)}")
            elif cmd == "blink":
                p, n = int(parts[1]), int(parts[2])
                ensure_output(p)
                for _ in range(n):
                    board.digital_write(p, 1); time.sleep(0.25)
                    board.digital_write(p, 0); time.sleep(0.25)
    finally:
        board.shutdown()

if __name__ == "__main__":
    main()
'''))

story.append(P("3.3 运行", h2))
story.append(code_block("python telemetrix_control.py"))
story.append(P(
    "看到 <b>Connected COM7</b> 即成功, 可以开始敲命令。"
    "第一次运行会显示 <i>Waiting 1 seconds(arduino_wait) for Arduino devices to reset...</i>"
    "耐心等 1-2 秒即可。",
    body,
))
story.append(P(
    "判断固件是否正确: 成功握手后, R4 WiFi 的 12x8 LED 矩阵会显示 "
    "<b>Serial</b> 字样滚动; 如果一直显示单个字母 P 且 Python 报 ID 错误, "
    "说明烧错固件了, 回到 2.3 节重烧 SerialUSB 版本。",
    note,
))

story.append(P("3.4 成功运行的标志", h2))
story.append(P(
    "运行 <b>python telemetrix_control.py</b> 后, 终端应该打印类似下面的内容 "
    "(版本号可能略有不同):",
    body,
))
story.append(code_block('''Telemetrix4UnoR4 firmware version: 1.0
Arduino compatible device found and connected to COM7
Waiting for Arduino to reset
Reset Complete

Retrieving Telemetrix4UnoR4WiFi firmware ID...
Telemetrix4UnoR4WiFi firmware version: 1.0.4
已连接 COM7
命令:
  on <pin>              数字高电平
  off <pin>             数字低电平
  pwm <pin> <0-255>     PWM 输出
  ...
>>>'''))
story.append(P(
    "看到 <b>>>></b> 提示符即可开始敲命令。强烈建议第一条命令就敲:", body,
))
story.append(code_block("blink 13 5"))
story.append(P(
    "板载 LED (13 号引脚) 应该闪烁 5 次。看到闪烁就代表整条链路 "
    "(Python 代码 → USB → Arduino 固件 → GPIO → LED) 完全打通, 你已经成功入门。",
    note,
))

story.append(P("3.5 R4 Minima 用户的差异", h2))
story.append(P(
    "若使用 R4 Minima 板子, 把脚本开头两行改为:",
    body,
))
story.append(code_block('''from telemetrix_uno_r4.minima.telemetrix_uno_r4_minima import telemetrix_uno_r4_minima
board = telemetrix_uno_r4_minima.TelemetrixUnoR4Minima(com_port=PORT)
# Minima 没有 transport_type 参数, 不要传'''))

# ============ 4. 命令示例 ============
story.append(P("四、交互命令速查", h1))
data = [
    ["命令", "作用", "示例"],
    ["on <pin>", "数字引脚置高电平", "on 13"],
    ["off <pin>", "数字引脚置低电平", "off 13"],
    ["blink <pin> <次数>", "板载或外接 LED 闪烁", "blink 13 5"],
    ["pwm <pin> <0-255>", "PWM 输出 (调光/调速)", "pwm 9 128"],
    ["aread <pin>", "读模拟输入 A0-A5", "aread 0"],
    ["q", "退出程序", "q"],
]
tbl = Table(data, colWidths=[4.2*cm, 6.5*cm, 4.5*cm])
tbl.setStyle(TableStyle([
    ("FONTNAME", (0,0), (-1,-1), CN_FONT),
    ("FONTSIZE", (0,0), (-1,-1), 10),
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0B5394")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.4, colors.grey),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.whitesmoke, colors.white]),
    ("LEFTPADDING", (0,0), (-1,-1), 6),
    ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
]))
story.append(tbl)
story.append(Spacer(1, 0.4*cm))
story.append(P(
    "板载 LED 在 13 号引脚, 最适合用来第一次验证。先运行 <b>blink 13 5</b>, "
    "如果板载 LED 闪烁 5 次, 说明整个链路已经跑通。",
    note,
))

# ============ 5. 实验任务 ============
story.append(P("五、实验任务", h1))
story.append(P(
    "<b>任务 1</b> — 点亮板载 LED: 运行脚本后输入 <b>on 13</b>, 观察 LED 点亮; "
    "再输入 <b>off 13</b> 熄灭。",
    body,
))
story.append(P(
    "<b>任务 2</b> — 外接 LED 呼吸灯: 将一个 LED 经 220Ω 电阻接到 D9 (PWM 引脚) 和 GND。"
    "依次输入 <b>pwm 9 0</b>, <b>pwm 9 64</b>, <b>pwm 9 128</b>, <b>pwm 9 255</b>, 观察亮度变化。",
    body,
))
story.append(P(
    "<b>任务 3</b> — 读取电位器: 将电位器三脚分别接 5V、GND、A0。"
    "输入 <b>aread 0</b>, 旋转电位器再次读取, 观察数值变化 (0-1023)。",
    body,
))
story.append(P(
    "<b>任务 4 (进阶)</b> — 写一个 Python 循环: 持续读取 A0 的值, 当数值超过 500 时自动点亮 13 号引脚。"
    "提示: 不用交互命令, 直接在脚本里调用 board.digital_write / analog_read 的 API。",
    body,
))

# ============ 6. 常见问题 ============
story.append(P("六、常见问题 FAQ", h1))

faq = [
    ("Q: 编译时报错 Please edit Boards.h。",
     "A: 这是旧版 Firmata 库不支持 R4 造成的。请不要用 StandardFirmata, 改用 "
     "Telemetrix4UnoR4 库 (见第二章)。"),
    ("Q: TX 灯每秒规律闪烁 2 次, 板子没反应。",
     "A: R4 处于 bootloader 等待模式, 说明板子里没有有效的用户程序。"
     "重新上传一次 Telemetrix4UnoR4 示例即可。"),
    ("Q: Python 报错 Incorrect Arduino ID: None。",
     "A: 你用的 Python 包和固件不匹配。<b>通用的 telemetrix 包不支持 R4</b>, "
     "必须 pip install <b>telemetrix-uno-r4</b>。"),
    ("Q: Python 报错 Incorrect Arduino ID: [] (空列表)。",
     "A: 固件版本错了。R4 WiFi 用户最常见: 上传了 Telemetrix4UnoR4WIFI (走无线), "
     "但 Python 走 USB, 握手收到空数据。改烧 <b>Telemetrix4UnoR4SerialUSB</b>。"),
    ("Q: R4 WiFi 的 LED 矩阵上显示什么代表正常?",
     "A: 烧了 SerialUSB 固件后, 矩阵会滚动显示 <b>Serial</b> 字样。"
     "如果一直显示单个字母 <b>P</b>, 说明烧的是 WiFi 版固件, 正等待无线连接, 需换成 SerialUSB。"),
    ("Q: Python 报错 An IP address must be specified。",
     "A: TelemetrixUnoR4WiFi 类默认走 WiFi, 必须显式传 "
     "<b>transport_type=1</b> 才会走 USB 串口。"),
    ("Q: Python 报错 has no attribute TelemetrixUnoR4Wifi。",
     "A: 类名大小写敏感: <b>WiFi</b> 不是 <b>Wifi</b>。正确写法: "
     "<i>TelemetrixUnoR4WiFi</i>。"),
    ("Q: Python 报错 SerialException: could not open port。",
     "A: 串口被占用。检查: (1) Arduino IDE 的串口监视器是否还开着; "
     "(2) 是否有其他 Python 脚本在跑; (3) PORT 常量是否填对。"),
    ("Q: 命令打了但板子没反应。",
     "A: 检查引脚编号是否拼对; PWM 只能用于支持的引脚 (R4: D3/D5/D6/D9/D10/D11); "
     "确认 USB 线是数据线不是仅充电线。"),
    ("Q: 可以用这个方案控制舵机、步进电机、超声波吗?",
     "A: 可以。Telemetrix 官方支持 Servo、Stepper、HC-SR04、DHT、I2C 等。"
     "查看 telemetrix-uno-r4 GitHub 仓库的 examples 目录。"),
]
for q, a in faq:
    story.append(P(f"<b>{q}</b>", body))
    story.append(P(a, body))

# ============ 附录 ============
story.append(P("七、参考资源", h1))
story.append(P(
    "• Telemetrix Python 文档: https://mryslab.github.io/telemetrix/<br/>"
    "• Telemetrix4UnoR4 源码: https://github.com/MrYsLab/Telemetrix4UnoR4<br/>"
    "• Arduino R4 官方文档: https://docs.arduino.cc/hardware/uno-r4-minima<br/>",
    body,
))

story.append(Spacer(1, 1*cm))
story.append(P(
    "<i>本教程由课程组整理, 欢迎反馈与改进建议。</i>",
    ParagraphStyle("Foot", parent=body, alignment=1, textColor=colors.grey),
))


# ---------- 生成 ----------
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "Arduino_R4_Python_Tutorial.pdf")
doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=2*cm, rightMargin=2*cm,
    topMargin=2*cm, bottomMargin=2*cm,
    title="Arduino R4 + Python Tutorial",
)
doc.build(story)
print(f"PDF 已生成: {OUT}")
print(f"使用字体: {CN_FONT}")
