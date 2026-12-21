"""
Plot x(t)=cos(t), y(t)=-sin(t) and their tangents at t=3pi/2.
Outputs ode-sincos-demo.png in the same directory.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def tangent_line(t: np.ndarray, t0: float, value: float, slope: float) -> np.ndarray:
    """Return the tangent line at (t0, value)."""
    return value + slope * (t - t0)


def draw_gradient_triangle(
    ax: plt.Axes, t0: float, value: float, slope: float, color: str, rise: str
) -> None:
    """Draw a gradient triangle with a unit horizontal side."""
    t_end = t0 + 1
    value_end = value + slope
    ax.plot([t0, t_end], [value, value], color=color, linewidth=2)
    ax.plot([t_end, t_end], [value, value_end], color=color, linewidth=2)
    ax.plot([t0, t_end], [value, value_end], color=color, linewidth=2.2)
    ax.text(t0 + 0.5, value + 0.06, r"$\Delta t=1$", color=color, ha="center")
    ax.text(t_end + 0.08, (value + value_end) / 2, rise, color=color, va="center")


def main() -> None:
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    t = np.linspace(0, 2 * np.pi, 600)
    ax.plot(t, np.cos(t), color="navy", linewidth=2.5, label=r"$x(t)=\cos(t)$")
    ax.plot(t, -np.sin(t), color="darkgreen", linewidth=2.5, label=r"$y(t)=-\sin(t)$")

    t0 = 3 * np.pi / 2
    x0, y0 = np.cos(t0), -np.sin(t0)
    ax.axvline(t0, color="gray", linestyle="--", linewidth=1.4, zorder=1)
    tangent_t = np.linspace(t0 - 0.4, t0 + 1.15, 100)
    ax.plot(tangent_t, tangent_line(tangent_t, t0, x0, y0), "--", color="crimson", linewidth=2)
    y_tangent_t = np.linspace(t0 - 0.6, t0 + 0.6, 100)
    ax.plot(y_tangent_t, tangent_line(y_tangent_t, t0, y0, -x0), "--", color="darkorange", linewidth=2)
    draw_gradient_triangle(ax, t0, x0, y0, "crimson", r"$\Delta x=1$")
    ax.scatter([t0, t0], [x0, y0], color=["crimson", "darkorange"], zorder=5)

    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$x(t),\ y(t)$")
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-1.2, 1.3)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(loc="upper left", framealpha=0.95)
    fig.tight_layout()
    output_path = Path(__file__).with_name("ode-sincos-demo.png")
    fig.savefig(output_path, dpi=150, bbox_inches="tight", facecolor="white")
    print("Generated: " + output_path.name)
    plt.close(fig)


if __name__ == "__main__":
    main()
