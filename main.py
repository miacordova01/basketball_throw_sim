import mujoco
import mujoco.viewer
import numpy as np

model = mujoco.MjModel.from_xml_path("models/world.xml")
data = mujoco.MjData(model)

time = 0

with mujoco.viewer.launch_passive(model, data) as viewer:

    while viewer.is_running():

        # Move hoop sinusoidally
        data.qpos[7] = 0.5 * np.sin(time)

        mujoco.mj_step(model, data)

        viewer.sync()

        time += 0.01
