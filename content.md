It is possible to represent many different systems as one or more variables which vary over some independent variable. For some of these systems, the rate of change of these variables can be expressed as a function of the variables themselves and the independent variable. Such systems can be described using Ordinary Differential Equations (ODEs).

# Boundary Conditions

Many ODEs require additional information to determine a unique solution. This additional information is provided in the form of boundary conditions, which specify the values of the variables (or some property of the variables, such as their derivative) at certain points of the independent variable.

# Example

Consider the set of ODEs:

$$
\frac{\text{d}x}{\text{d}t} &= y \\
\frac{\text{d}y}{\text{d}t} &= -x
$$

In this system there happen to be two different variables, $x$ and $y$, which evolve over time. Without going into detail about the solution process, the general solution to this system of ODEs is:

$$
x(t) &= A \cos(t) + B \sin(t) \\
y(t) &= -A \sin(t) + B \cos(t)
$$

where $A$ and $B$ are constants which are determined by the boundary conditions of the system. One possible solution might occur if we knew that $x(0) = 1$ and $y(0) = 0$, which leads us to $A = 1$ and $B = 0$. This solution is shown in the figure below:

![A graph showing the solution to the ODEs with $A=1$ and $B=0$. The red dashed line represents the tangent to $x(t)$ at $t=3\pi/2$. The gradient triangle illustrates the slope of the tangent, which is equal to $dx/dt=y=1$](resources/ode-sincos-demo.png)

In above figure, we can examine that the gradient of the lines at different points in time to check our initial equations are fulfilled. For example, we can examine the point $t = \frac{3\pi}{2} \approx 4.71$:

$$
\left. \frac{\text{d}y}{\text{d}t} \right|_{t=\frac{3\pi}{2}} &= 0 = \left. -x \right|_{t=\frac{3\pi}{2}} \\
\left. \frac{\text{d}x}{\text{d}t} \right|_{t=\frac{3\pi}{2}} &= 1 = \left. y \right|_{t=\frac{3\pi}{2}}
$$

This helps to verify that our solution satisfies the original ODEs at this specific point in time.

# Methods of Solution

Some ODEs (such as the one in our example) can be solved analytically, meaning we can find an explicit formula for the solution. However, many ODEs cannot be solved in this way, and we must resort to numerical methods to approximate the solution.