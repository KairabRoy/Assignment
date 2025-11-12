# Curve Fitting Result — Assignment for Research and Development / AI

This repository contains a script to estimate the unknown parameters 
$\theta$, $M$, and $X$ from the provided `xy_data.csv`, containing points lying 
on the following parametric curve:

\[
x(t) = t\cos(\theta) - e^{M|t|}\sin(0.3t)\sin(\theta) + X
\]
\[
y(t) = 42 + t\sin(\theta) + e^{M|t|}\sin(0.3t)\cos(\theta)
\]

---

## Parameter Ranges

\[
0^\circ < \theta < 50^\circ, \quad -0.05 < M < 0.05, \quad 0 < X < 100
\]

---

## Files Included
- `fit_curve.py`: Python script that fits the model to `xy_data.csv` using nonlinear least squares.  
  It assumes the parameter $t$ is uniformly sampled over the range $6 < t < 60$.
- `xy_data.csv`: provided data points.
- `fit_results.csv`: saved observed vs predicted coordinates for each $t$.

---

## Estimated Results

\[
\begin{aligned}
\theta &= 0.174533~\text{rad} = 10.000000^\circ \\
M &= 0.030000 \\
X &= 10.000000 \\
\text{Average L1 error} &= 128.73219
\end{aligned}
\]

---

## Notes on Method

- The input file was assumed to contain $n$ points corresponding to uniformly spaced values of $t$ in $(6,60)$.  
- The fitting used `scipy.optimize.least_squares` to minimize the combined residuals of $x$ and $y$.  
- Bound constraints on parameters were enforced during optimization.  

---

## Possible Improvements

1. Extend the fitting to include $t_i$ as variables when sampling is not uniform (with monotonicity constraints).  
2. Use robust loss functions such as Huber or Soft L1 to handle outliers.  
3. Add a Jupyter Notebook for visual analysis, residual plots, and convergence diagnostics.

---

## Visualization (Desmos)

The model can be visualized in Desmos as:

\[
\Big(
t\cos(0.174533) - e^{0.03|t|}\sin(0.3t)\sin(0.174533) + 10, \;
42 + t\sin(0.174533) + e^{0.03|t|}\sin(0.3t)\cos(0.174533)
\Big)
\]

---

## Summary

This study demonstrates parameter estimation of a nonlinear parametric model using bounded least squares optimization in Python.  
The results and visualizations provide insight into the curve’s geometric properties and sensitivity to parameters $\theta$, $M$, and $X$.
