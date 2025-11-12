# Curve Fitting Result — Assignment for Research and Development / AI

This repository contains a script to estimate the unknown parameters θ, M, and X from the provided `xy_data.csv` of points lying on the parametric curve.

Model (LaTeX):
\[
x(t)=t\cos(\theta)-e^{M|t|}\sin(0.3t)\sin(\theta)+X
\]
\[
y(t)=42+t\sin(\theta)+e^{M|t|}\sin(0.3t)\cos(\theta)
\]

Parameter ranges enforced during fitting:
- \(0^\circ < \theta < 50^\circ\)
- \(-0.05 < M < 0.05\)
- \(0 < X < 100\)

Files:
- `fit_curve.py`: Python script that fits the model to `xy_data.csv` using nonlinear least squares. It assumes the parameter t is uniformly sampled over the given range 6 < t < 60.
- `xy_data.csv`: provided data points.
- `fit_results.csv`: saved observed vs predicted coordinates for each t.

Estimated results (from `fit_curve.py`):

- theta = 0.516318 rad (29.582829°)
- M = -0.05
- X = 55.013614
- Average L1 error = 25.401462

Notes on method:
- I assumed the input file lists points in the order corresponding to uniformly spaced t in (6,60). With n points, I set t = linspace(6,60,n).
- Used `scipy.optimize.least_squares` to minimize the combined residuals for x and y.
- Bounds were applied as specified.

Next steps / improvements:
- Fit t as well (if sampling is not uniform) by treating t_i as additional unknowns — requires constraints to enforce monotonicity.
- Try alternative error metrics (L1 directly) or robust loss to reduce influence of outliers.
- Provide a Jupyter notebook with plots and step-by-step diagnostics.

Desmos/Visualization:
The model can be transcribed to Desmos as:

`(t*cos(0.516318) - e^( -0.05*abs(t) )*sin(0.3t)*sin(0.516318) + 55.013614, 42 + t*sin(0.516318) + e^( -0.05*abs(t) )*sin(0.3t)*cos(0.516318) )`

Replace the exponential sign if you prefer a positive M.

---

If you want, I can now refine the fit by allowing t to be unknown or by using a robust loss; or I can prepare a PDF-ready report with the LaTeX equations and plots.
