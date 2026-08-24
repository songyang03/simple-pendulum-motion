from matplotlib import pyplot as plt
from pendulum.pendulum_sim import theta, omega
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False  
fig = plt.figure(figsize=(14, 5))
ax = fig.add_subplot(1, 1, 1)
ax.plot(theta, omega, lw=1.5)
ax.set_xlabel("摆角 (rad)")
ax.set_ylabel("角速度 (rad/s)")
ax.set_title("相图")
plt.show()