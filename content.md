It is possible to represent many different systems as a series of variables which vary over some independent variable (often time). For some of these systems, the rate of change of these variables can be expressed as a function of the variables themselves and the independent variable. Such systems can be described using Ordinary Differential Equations (ODEs).

If we know the initial values of the variables at a given point of the independent variable, we can use the ODEs to determine how the variables evolve over time. This process is known as solving the ODEs.

# Example

In this simple example, we consider a single variable $x$ which we expect to change over time $t$. We can describe the rate of change of $x$ with respect to $t$ using an ODE:

$$
\frac{\text{d}x}{\text{d}t} = x
$$

Without going into details of the solution process, it can be shown that the solution to this ODE is:

$$
x(t) = x(0) e^{t}
$$

where $x(0)$ is the initial value of $x$ at time $t = 0$. This means if we know the initial value of $x$, we can determine its value at any later time $t$.

![A graph showing the analytical solution and tangent lines. The tangent lines have associated right-angled triangles that illustrate the relationship between the slope of the tangent and the changes in the variables. The left triangle corresponds to the tangent at $(t,x)=(0,1)$ and has a gradient of 1 and the right triangle corresponds to the tangent at $(t,x)=(\ln(2),2)$ and has a gradient of 2.](resources/ode-tangent-demo.png)

The figure above plots the solution and visually shows the tangent lines at specific points along the curve. The right-angled triangles illustrate the gradient of the tangent lines, which corresponds to the rate of change of the variable at those points. The left triangle corresponds to the tangent at $(t,x)=(0,1)$ and has a gradient of 1, while the right triangle corresponds to the tangent at $(t,x)=(\ln(2),2)$ and has a gradient of 2.

# Methods of Solution

Some ODEs (such as the one in our example) can be solved analytically, meaning we can find an explicit formula for the solution. However, many ODEs cannot be solved in this way, and we must resort to numerical methods to approximate the solution.