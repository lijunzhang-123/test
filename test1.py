import Arm_Lib
import keyboard
print("说明：左右键操控方向，上下键操控上下，AD操控爪子旋转，WS操控爪子开合。")
angle_1 = 90
angle_2_3_4 = 90
angle_5 = 135
angle_6 = 90
Arm = Arm_Lib.Arm_Device(com='COM3')
def left(angle):
    Arm.Arm_serial_servo_write(1,angle,500)
def up(height):
    for i in range(2,5):
        Arm.Arm_serial_servo_write(i, height, 500)
def rotate(angle):
    Arm.Arm_serial_servo_write(5, angle, 500)
def jaw(angle):
    Arm.Arm_serial_servo_write(6, angle, 500)
while True:
    if keyboard.is_pressed('left'):
        angle_1 = min(angle_1 + 1, 180)
        left(angle_1)
    if keyboard.is_pressed('right'):
        angle_1 = max(angle_1 - 1,0)
        left(angle_1)
    if keyboard.is_pressed('up'):
        angle_2_3_4 = max(angle_2_3_4 - 1,0)
        up(angle_2_3_4)
    if keyboard.is_pressed('down'):
        angle_2_3_4 = min(angle_2_3_4 + 1,180)
        up(angle_2_3_4)
    if keyboard.is_pressed('a'):
        angle_5 = min(angle_5 + 1,270)
        rotate(angle_5)
    if keyboard.is_pressed('d'):
        angle_5 = max(angle_5 - 1,0)
        rotate(angle_5)
    if keyboard.is_pressed('w'):
        angle_6 = min(angle_6 + 1,180)
        jaw(angle_6)
    if keyboard.is_pressed('s'):
        angle_6 = max(angle_6 - 1,0)
        jaw(angle_6)
    if keyboard.is_pressed('space'):
        left(90)
        up(90)
        rotate(135)
        jaw(90)
    if keyboard.is_pressed('esc'):
        break
