spring-mass-damper-simulation

You can choose setting and simulate vivration



 dt  |euler_error|heun_error
------------------------------
0.001|  7.454e-04|  7.739e-07
0.005|  3.880e-03|  1.936e-05
 0.01|  8.173e-03|  7.749e-05
 0.02|  1.866e-02|  3.102e-04
 0.05|  9.204e-02|  1.942e-03
  0.1|  1.113e+00|  7.825e-03
  1.0|  9.568e+03|  3.219e+05

As delta increased, the error of Heun's method (improved Euler method) grew larger than that of the Euler method.

Euler's Method（オイラー法）
It updates the next state using only the slope (rate of change) at the current time step. Because it moves linearly along the tangent over delta, it is first-order accurate and accumulates error easily when the curve bends or delta is large.

Heun's Method / Improved Euler Method（ホイン法・改良オイラー法）
It first predicts a provisional next state using Euler's method, evaluates the slope at that predicted point, and then averages the initial and predicted slopes to update the actual next state. Averaging the two slopes improves accuracy to second order.

Exact Solution（理論解）
It evaluates the analytical formula for underdamped free vibration directly using the system parameters ($m, c, k$), initial conditions ($x_0, v_0$), and time array $t$ without step-by-step numerical integration.   

SciPy (solve_ivp)It solves the system of first-order differential equations for position and velocity using an adaptive numerical ODE solver with strict relative and absolute tolerances (rtol=1e-8, atol=1e-10) evaluated at t_eval.

https://spring-mass-damper.onrender.com/
