from gpiozero import Serial
from time import sleep

# 配置串口（与STM32参数严格一致）
ser = Serial(
    port='/dev/ttyAMA0',  # 树莓派UART0设备文件（老版本用/dev/ttyS0）
    baudrate=9600,
    parity='N',  # 无校验位（None→'N'）
    stopbits=1,
    bytesize=8,
    timeout=1  # 超时1秒
)

print("GPIOZero 串口接收启动，等待STM32数据...")
try:
    while True:
        if ser.available > 0:  # 检测是否有数据
            # 读取一行数据（自动处理换行符），解码为字符串
            data = ser.readline().decode('utf-8').strip()
            print(f"接收成功：{data}")
        sleep(0.1)  # 降低CPU占用
except KeyboardInterrupt:
    ser.close()
    print("通讯结束")