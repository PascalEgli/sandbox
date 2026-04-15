#!/usr/bin/env python3

import numpy as np
import pandas as pd
from IPython import embed
import matplotlib.pyplot as plt

STATE_PATH = "/home/pasegli/git/sandbox/rsc/state0.csv"
TIMESTAMPS_PATH = "/home/pasegli/git/sandbox/rsc/state_timestamp0.csv"
PLOT_SECS = 100

states = pd.read_csv(STATE_PATH)
timestamps = pd.read_csv(TIMESTAMPS_PATH)

commands = states["CAN_Joystk4YAxisPos_Action"].iloc[1:].to_numpy(dtype=np.float64)
commands_t = timestamps["CAN_Joystk4YAxisPos_Action"].iloc[1:].to_numpy(dtype=np.float64)

motor_rpm_right = states["Right_Drive_Motor_Speed"].iloc[1:].to_numpy(dtype=np.float64)
motor_rpm_right_t = timestamps["Right_Drive_Motor_Speed"].iloc[1:].to_numpy(dtype=np.float64)
motor_rpm_left = states["Left_Drive_Motor_Speed"].iloc[1:].to_numpy(dtype=np.float64)
motor_rpm_left_t = timestamps["Left_Drive_Motor_Speed"].iloc[1:].to_numpy(dtype=np.float64)


commands_t -= commands_t[0]  # make relative timestamps
motor_rpm_right_t -= motor_rpm_right_t[0]
motor_rpm_left_t -= motor_rpm_left_t[0]

dt = np.mean(np.diff(commands_t))
plot_steps = int(PLOT_SECS / dt)

plt.plot(commands_t[:plot_steps], commands[:plot_steps], label="command")
plt.plot(motor_rpm_right_t[:plot_steps], motor_rpm_right[:plot_steps], label="right motor rpm")
plt.plot(motor_rpm_left_t[:plot_steps], motor_rpm_left[:plot_steps], label="left motor rpm")
plt.grid()
plt.legend()
plt.xlabel("time (s)")

embed()
