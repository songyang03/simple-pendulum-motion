from matplotlib import pyplot as plt
from pendulum.pendulum_sim import L, theta, omega,x,y
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False  
fig, ax = plt.subplots(figsize=(5, 5))
ax.plot(x, y, lw=1.5, label="轨迹")
ax.plot([0, x[-1]], [0, y[-1]], "o-", lw=2, label="摆杆")
ax.set_xlim(-L * 1.2, L * 1.2)
ax.set_ylim(-L * 1.2, L * 0.2)
ax.set_aspect("equal")
ax.axhline(0, color="gray", lw=0.8, ls="--")
ax.legend()
plt.show()