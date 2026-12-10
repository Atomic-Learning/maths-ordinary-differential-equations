#!/usr/bin/env python3
"""
Generate a plot for dx/dt = x with x(0)=1 and tangents at x=1 and x=2.
Outputs to ode-tangent-demo.png in the same directory.
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


def x_of_t(t: np.ndarray) -> np.ndarray:
    """Analytical solution for dx/dt = x with x(0)=1."""
    return np.exp(t)


def tangent_line(t: np.ndarray, t0: float, x0: float, slope: float) -> np.ndarray:
    """Line tangent to x(t) at (t0, x0) with a given slope."""
    return x0 + slope * (t - t0)


def draw_gradient_triangle(
    ax: plt.Axes, t0: float, x0: float, slope: float, dt: float, color: str
) -> None:
    """Draw a right triangle whose hypotenuse lies on the tangent line."""
    t_end = t0 + dt
    x_end = tangent_line(np.array([t_end]), t0, x0, slope)[0]

    ax.plot([t0, t_end], [x0, x0], color=color, linewidth=2.0)
    ax.plot([t_end, t_end], [x0, x_end], color=color, linewidth=2.0)
    ax.plot([t0, t_end], [x0, x_end], color=color, linewidth=2.2, alpha=0.95)

    ax.annotate(
        "",
        xy=(t0, x0 - 0.12),
        xytext=(t_end, x0 - 0.12),
        arrowprops=dict(arrowstyle="<->", color=color, linewidth=1.3),
    )
    delta_t = abs(t_end - t0)
    ax.text(
        (t0 + t_end) / 2,
        x0 - 0.24,
        rf"$\Delta t = {delta_t:.1f}$",
        color=color,
        fontsize=11,
        ha="center",
    )

    delta_x = abs(x_end - x0)
    x_mid = (x0 + x_end) / 2
    x_offset = 0.02 if slope <= 1.2 else 0.03
    ax.annotate(
        "",
        xy=(t_end + x_offset, x0),
        xytext=(t_end + x_offset, x_end),
        arrowprops=dict(arrowstyle="<->", color=color, linewidth=1.3),
    )
    ax.text(
        t_end + x_offset + 0.02,
        x_mid,
        rf"$\Delta x = {delta_x:.1f}$",
        color=color,
        fontsize=11,
        va="center",
    )


fig, ax = plt.subplots(figsize=(10, 6), dpi=150)

t = np.linspace(-0.4, 1.2, 600)
x = x_of_t(t)

# Tangency points where x=1 and x=2
t1, x1 = 0.0, 1.0
t2, x2 = np.log(2.0), 2.0

# From the ODE dx/dt = x, the gradient at each point is x itself
m1 = x1
m2 = x2

t_local_1 = np.linspace(t1 - 0.35, t1 + 0.35, 100)
t_local_2 = np.linspace(t2 - 0.25, t2 + 0.35, 100)

ax.plot(t, x, color="navy", linewidth=2.5, label=r"Solution: $x(t)=e^t$")
ax.plot(t_local_1, tangent_line(t_local_1, t1, x1, m1), "--", color="crimson", linewidth=2, label=r"Tangent at $(t,x)=(0,1)$")
ax.plot(t_local_2, tangent_line(t_local_2, t2, x2, m2), "--", color="darkgreen", linewidth=2, label=r"Tangent at $(t,x)=(\ln(2),2)$")

# Gradient triangles using tangent segments as hypotenuse
draw_gradient_triangle(ax, t1, x1, m1, dt=0.3, color="crimson")
draw_gradient_triangle(ax, t2, x2, m2, dt=0.3, color="darkgreen")

ax.scatter([t1, t2], [x1, x2], color=["crimson", "darkgreen"], zorder=5)

ax.set_title(r"Solution to $\frac{dx}{dt}=x$", fontsize=14)
ax.set_xlabel("t", fontsize=12)
ax.set_ylabel("x(t)", fontsize=12)
ax.grid(True, linestyle="--", alpha=0.35)
ax.set_xlim(-0.4, 1.2)
ax.set_ylim(0.5, 3.5)
ax.legend(loc="upper left", framealpha=0.95)

plt.tight_layout()
output_path = Path(__file__).with_name("ode-tangent-demo.png")
plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor="white")
print("Generated: " + output_path.name)
plt.close()
