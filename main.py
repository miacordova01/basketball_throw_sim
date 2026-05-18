import mujoco
import mujoco.viewer
import numpy as np
from control.throw_controller import compute_throw_velocity

model = mujoco.MjModel.from_xml_path("models/world.xml")
data = mujoco.MjData(model)

time = 0.0

ball_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "ball")
hoop_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "hoop")

def get_body_pos(data, body_id):
    return data.xpos[body_id].copy()

try:
    viewer = mujoco.viewer.launch_passive(model, data)
except Exception as e:
    print("Viewer failed to launch:", e)
    print("Try running on a machine with OpenGL support.")
    exit()

while viewer.is_running():
    # Hoop motion
    data.qpos[-1] = 0.5 * np.sin(time)

    ball_pos = get_body_pos(data, ball_id)
    hoop_pos = get_body_pos(data, hoop_id)

    # Throw trigger
    if abs(time - 2.0) < 0.01:
        v = compute_throw_velocity(ball_pos, hoop_pos)
        data.qvel[:3] = v

    mujoco.mj_step(model, data)
    viewer.sync()

    time += 0.01
