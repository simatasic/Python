from time import time

from pysimverse import Drone


drone = Drone()
drone.connect()


drone.take_off(90, 108)
drone.get_frame()
drone.streamon()
drone.set_speed(100)
drone.rotate(-95)
drone.move_forward(145)
drone.move_up(10)
drone.rotate(80)
drone.move_forward(200)
drone.rotate(90)
drone.move_forward(200)
drone.move_up(50)
drone.move_forward(80)


# left_right = 0
# forward_backward = 50
# up_down = 0
# yaw = 0
# go = True

# while go:
#     drone.send_rc_control(left_right, forward_backward, up_down, yaw)

drone.land()
