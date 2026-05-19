from pysimverse import Drone
import time
import msvcrt
import keyboard
import cv2


drone = Drone()
drone.connect()
drone.streamon()
drone.take_off(150, 50)


left_right = 0
forward_backward = 0
up_down = 0
yaw = 0

try:
    while True:
        frame, is_sucess = drone.get_frame()
        if is_sucess:
            frame = cv2.resize(frame, (360, 240))
            cv2.imshow("Image", frame)
            cv2.waitKey(1)

        if msvcrt.kbhit():
            key = msvcrt.getch().decode("utf-8")
            if keyboard.is_pressed("w"):
                up_down = 50
            if keyboard.is_pressed("s"):
                up_down = -50
            if key == "a":
                left_right = -50
            if key == "d":
                left_right = 50
            if key == "i":
                forward_backward = 50
            if key == "k":
                forward_backward = -50
            if key == "j":
                yaw = -0.3
            if key == "l":
                yaw = 0.3
            if key == " ":
                left_right = 0
                forward_backward = 0
                up_down = 0
                yaw = 0
            if key == "z":
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                file_name = f"scrshot_{timestamp}.jpg"
                cv2.imwrite(file_name, frame)

        drone.send_rc_control(left_right, forward_backward, up_down, yaw)


except KeyboardInterrupt:
    drone.land()
