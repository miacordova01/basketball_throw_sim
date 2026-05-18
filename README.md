# Basketball Throw Simulation (CS225A)

## Project Overview
Simulation of a Flexiv Rizon 4-style robotic arm throwing a basketball into a moving hoop on a linear rail using MuJoCo.

## Features
- Simplified 7-DOF robotic arm (Flexiv-like structure FOR NOW will fix later tn)
- 4-finger gripper (abstracted end-effector)
- Half-dome ball cradle
- Moving hoop on sinusoidal rail motion
- Ballistic throw controller

## How to Run
```bash
pip install mujoco numpy
python main.py

##Current Status
the sim code is pretty much complete, local terminal is giving me issues but maybe try from your end and see if it works. Should be completely worked out by tonight

##Next Steps
-replace simplified arm with the flexiv rizon 4 
-improve controller
-maybe add a sort of scoring detection for hoop entry?
