import numpy as np
from scipy.integrate import solve_ivp

L = 1.0          # 摆长
g = 9.8          # 重力加速度

def pendulum(t, y):
    theta, omega = y
    return [omega, -(g / L) * np.sin(theta)]

theta0 = np.radians(180)   # 初始摆角
omega0 = 1.0              # 初始角速度
t_span = (0, 10)
t_eval = np.linspace(*t_span, 300)

sol = solve_ivp(
    pendulum, t_span, [theta0, omega0],
    t_eval=t_eval, rtol=1e-9
)

theta,omega= sol.y
x = L * np.sin(theta)
y = -L * np.cos(theta)