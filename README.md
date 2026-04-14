# Arduino UNO R4 + Python 控制教程

用 Python 直接控制 Arduino UNO R4(Minima / WiFi)开发板 —— 点亮 LED、输出 PWM、读取模拟传感器,**无需编写任何 Arduino 代码**。

本仓库是一份面向学生的完整入门教程,含 PDF 文档、可直接运行的 Python 控制脚本、以及生成 PDF 的源代码。

## 📖 从哪里开始

**新手请直接阅读 PDF:** [Arduino_R4_Python_Tutorial.pdf](Arduino_R4_Python_Tutorial.pdf)

PDF 覆盖了从零开始的全部步骤:硬件准备、固件烧录、Python 环境、交互命令、实验任务、常见问题。

## 🚀 快速上手(TL;DR)

1. **Arduino IDE** 装库 `Telemetrix4UnoR4`(Manage Libraries 搜索)
2. 烧录对应的 SerialUSB 固件:
   - R4 **WiFi**: `File → Examples → Telemetrix4UnoR4 → WIFI → Telemetrix4UnoR4SerialUSB`
   - R4 **Minima**: `File → Examples → Telemetrix4UnoR4 → Minima → Telemetrix4UnoR4Minima`
3. 安装 Python 包:
   ```bash
   pip install telemetrix-uno-r4
   ```
4. 修改 [telemetrix_control.py](telemetrix_control.py) 里的 `PORT = "COM7"` 为你自己的端口
5. 运行:
   ```bash
   python telemetrix_control.py
   ```
6. 出现 `>>>` 后敲:
   ```
   blink 13 5
   ```
   板载 LED 闪 5 次 = 成功!

## 📁 文件说明

### 最终方案(推荐使用)

| 文件 | 作用 |
|---|---|
| [telemetrix_control.py](telemetrix_control.py) | **主控制脚本** —— 交互式命令行控制 Arduino |
| [Arduino_R4_Python_Tutorial.pdf](Arduino_R4_Python_Tutorial.pdf) | **完整中文教程**(学生用这个) |
| [make_doc.py](make_doc.py) | PDF 生成脚本(用 reportlab,修改后可重新生成) |

### 探索过程中的中间产物(仅供参考)

这些是走通最终方案之前尝试过的其他思路,保留以便对比学习:

| 文件 | 说明 |
|---|---|
| `arduino_control.py` / `arduino_control.ino` | 方案 1:自己写 Arduino 串口协议 |
| `firmata_control.py` | 方案 2:用 Firmata 协议(R4 不兼容,失败) |
| `arduino_all_in_one.py` | 方案 3:一体化自动化脚本 |

**最终采用的是 Telemetrix 方案**,因为它原生支持 R4、持续维护、功能覆盖广(GPIO、PWM、I2C、舵机、超声波、步进电机等)。

## 🎯 支持的命令

| 命令 | 作用 | 示例 |
|---|---|---|
| `on <pin>` | 数字引脚置高电平 | `on 13` |
| `off <pin>` | 数字引脚置低电平 | `off 13` |
| `blink <pin> <次数>` | LED 闪烁 | `blink 13 5` |
| `pwm <pin> <0-255>` | PWM 输出 | `pwm 9 128` |
| `aread <pin>` | 读模拟输入 A0-A5 | `aread 0` |
| `q` | 退出 | `q` |

## ❓ 常见问题速查

| 报错/现象 | 原因 | 解决 |
|---|---|---|
| `Please edit Boards.h` | 旧 Firmata 库不支持 R4 | 改用 Telemetrix |
| `Incorrect Arduino ID: None` | Python 包装错了 | `pip install telemetrix-uno-r4` |
| `Incorrect Arduino ID: []` | 固件版本错(烧了 WIFI 版) | 改烧 `Telemetrix4UnoR4SerialUSB` |
| `An IP address must be specified` | WiFi 类默认走无线 | 传 `transport_type=1` |
| LED 矩阵显示单个字母 `P` | 烧的是 WiFi 固件,等待无线 | 改烧 SerialUSB 版 |
| LED 矩阵滚动显示 `Serial` | ✅ 固件正确 | 无需处理 |
| `TX` 灯每秒闪 2 次 | 处于 bootloader 等待模式 | 重新上传固件 |

更多问题见 PDF 第六章 FAQ。

## 🔗 相关资源

- [Telemetrix Python 文档](https://mryslab.github.io/telemetrix-uno-r4/)
- [Telemetrix4UnoR4 Arduino 库源码](https://github.com/MrYsLab/Telemetrix4UnoR4)
- [telemetrix-uno-r4 Python 包](https://github.com/MrYsLab/telemetrix-uno-r4)
- [Arduino UNO R4 官方文档](https://docs.arduino.cc/hardware/uno-r4-minima)

## 📝 License

MIT

## 🙏 致谢

- Telemetrix 系列由 [Alan Yorinks](https://github.com/MrYsLab) 开发和维护
- 教程整理自教学过程中的真实调试经验,所有坑都是一次次踩过的 😅
