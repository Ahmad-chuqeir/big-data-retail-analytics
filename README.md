# Numerical ODE Solvers with MATLAB

An educational portfolio project based on numerical ODE coursework at HTW Dresden (November 2026). This is an AI-assisted reconstruction and extension, not a verbatim copy of the course submission.

## Methods

- Explicit Euler (order 1) and classical RK4 (order 4)
- Implicit Euler (order 1), trapezoidal rule (order 2)
- Two-stage Radau IIA (order 3), two-stage Gauss (order 4)
- Newton iteration for implicit scalar stages, with an analytic RHS derivative
- Adaptive step doubling with absolute local tolerance

## Experiments

1. Smooth test: $y'=-y$, $y(0)=1$, exact solution $e^{-t}$, on [0,1]. Compare maximum absolute errors as the step size decreases.
2. Stiff Prothero–Robinson test: $y'=\lambda(y-\sin t)+\cos t$, $\lambda=-10^6$, $y(0)=0$, on [0,7]. Exact solution: $\sin t$. Use Radau IIA and compare fixed and adaptive steps. The fixed step size for this demonstration is 0.01, rather than the original exercise's 0.0001.

The included figures and convergence CSV were generated with an independent Python/NumPy implementation solving the linear stage systems directly. They illustrate the same mathematical methods, not a MATLAB execution. The MATLAB Newton and adaptive code has not been run in MATLAB; reproduce and validate locally before using it in an interview. Local error tolerances do not guarantee the same global error.

### Convergence

![Convergence](convergence.png)

### Stiff test

![Stiff solution and error](stiff_solution.png)

## Run

Open the directory in MATLAB and run `main`. No extra toolbox is required. All solvers here are designed for scalar ODEs; RHS and derivative functions must support vectorized stage inputs.

## Files

- `main.m`: experiment driver
- `rk_coefficients.m`: Butcher tables
- `rk_step.m`: explicit stages and implicit Newton solve
- `solve_fixed.m`: fixed time stepping
- `solve_adaptive.m`: adaptive step doubling
- `convergence.csv`: independently generated reference results
- `convergence.png`, `stiff_solution.png`: reference plots
- `reference_plots.py`: independent plot generation (Python, NumPy, Matplotlib)

## Attribution

Based on course concepts and the Prothero–Robinson exercise discussed at HTW Dresden. No original lecture documents are included. Check course publication rules before publishing this portfolio reconstruction.
