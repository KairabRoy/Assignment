import numpy as np
import pandas as pd
from scipy.optimize import least_squares


def load_data(path):
    df = pd.read_csv(path)
    return df['x'].values, df['y'].values


def model(params, t):
    # params: [theta (rad), M, X]
    theta, M, X = params
    exp_term = np.exp(M * np.abs(t)) * np.sin(0.3 * t)
    x = t * np.cos(theta) - exp_term * np.sin(theta) + X
    y = 42 + t * np.sin(theta) + exp_term * np.cos(theta)
    return x, y


def residuals(params, t, x_obs, y_obs):
    x_pred, y_pred = model(params, t)
    res = np.concatenate([x_pred - x_obs, y_pred - y_obs])
    return res


def main():
    x_obs, y_obs = load_data('d:/Git/xy_data.csv')
    n = len(x_obs)
    # t is unknown but given range 6<t<60; assume points are sampled uniformly in this interval
    t = np.linspace(6, 60, n)

    # initial guesses: theta in radians (mid of 0..50 deg), M=0, X=mean(x)
    theta0 = np.deg2rad(25)
    M0 = 0.0
    X0 = float(np.mean(x_obs))
    p0 = [theta0, M0, X0]

    # bounds: theta (0,50 deg), M (-0.05,0.05), X (0,100)
    lb = [np.deg2rad(0.0)+1e-8, -0.05, 0.0]
    ub = [np.deg2rad(50.0)-1e-8, 0.05, 100.0]

    res = least_squares(residuals, p0, args=(t, x_obs, y_obs), bounds=(lb, ub), verbose=2, ftol=1e-12, xtol=1e-12)

    theta_est, M_est, X_est = res.x

    x_pred, y_pred = model(res.x, t)

    # compute L1 distance between uniformly sampled expected and predicted curves
    l1 = np.mean(np.abs(x_pred - x_obs) + np.abs(y_pred - y_obs))

    print('\nEstimated parameters:')
    print(f'theta (rad) = {theta_est:.6f}')
    print(f'theta (deg) = {np.rad2deg(theta_est):.6f}')
    print(f'M = {M_est:.6e}')
    print(f'X = {X_est:.6f}')
    print(f'Average L1 error = {l1:.6f}')

    # save predictions for inspection
    out = pd.DataFrame({'t': t, 'x_obs': x_obs, 'y_obs': y_obs, 'x_pred': x_pred, 'y_pred': y_pred})
    out.to_csv('d:/Git/fit_results.csv', index=False)


if __name__ == '__main__':
    main()
