import serial
import time

PORT = "COM7"
BAUD = 9600

def main():
    ser = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)  # wait for Arduino reset after opening port
    print(f"Connected to {PORT}")

    try:
        while True:
            cmd = input("Command (on/off/blink/q): ").strip().lower()
            if cmd == "q":
                break
            if cmd not in ("on", "off", "blink"):
                print("Unknown command")
                continue
            ser.write((cmd + "\n").encode())
            time.sleep(0.1)
            while ser.in_waiting:
                print("<", ser.readline().decode(errors="ignore").strip())
    finally:
        ser.close()
        print("Port closed")

if __name__ == "__main__":
    main()
