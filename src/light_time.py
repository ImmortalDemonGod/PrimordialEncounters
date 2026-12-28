"""Reduced DSN times. Fixed-background, single-year engineering model only."""

import numpy as np
import spiceypy as sp
from scipy.optimize import brentq

C = 299792.458
GM = 132712440041.27942


def equivalent(seconds):
    """One-way metres for a two-leg interval in seconds."""
    return seconds * C * 500


def state(body, t):
    """Barycentric J2000 state in km and km/s."""
    return sp.spkezr(str(body), t, "J2000", "NONE", "0")[0]


def leg(first, last, t0, t1):
    """Vacuum light time and solar monopole delay."""
    dist = np.linalg.norm(last - first)
    radii = np.linalg.norm(first - state(10, t0)[:3]) + np.linalg.norm(
        last - state(10, t1)[:3]
    )
    return dist / C + 2 * GM / C**3 * np.log1p(2 * dist / (radii - dist))


def clock(site, t):
    """TDB minus UTC including the leading topocentric term, no leap in 2007."""
    geo = state(399, t)
    return sp.deltet(t, "ET") + np.dot(geo[3:], state(site, t)[:3] - geo[:3]) / C**2


def travel(site, tr):
    """Solve backwards from receive time. Work with small positive intervals."""
    end = state(site, tr)[:3]
    down = up = 0.0
    for _ in range(15):
        old = (down, up)
        down = leg(state(4, tr - down)[:3], end, tr - down, tr)
        tb = tr - down
        up = leg(state(site, tb - up)[:3], state(4, tb)[:3], tb - up, tb)
        if max(abs(down - old[0]), abs(up - old[1])) < 2e-12:
            break
    else:
        raise ArithmeticError("light time failed to converge")
    tx = tb - up
    interval = down + up - clock(site, tr) + clock(site, tx)
    return interval, tx, tb


def independent(site, tr):
    """Bracket each leg separately using SPK positions and a logarithmic delay."""

    def xyz(body, t):
        return sp.spkpos(str(body), t, "J2000", "NONE", "0")[0]

    def solve(a, b, end):
        right = xyz(b, end)

        def residual(dt):
            left = xyz(a, end - dt)
            length = np.linalg.norm(left - right)
            radial = np.linalg.norm(left - xyz(10, end - dt)) + np.linalg.norm(
                right - xyz(10, end)
            )
            return (
                dt
                - length / C
                - 2 * GM / C**3 * np.log((radial + length) / (radial - length))
            )

        return brentq(residual, 0, 2200, xtol=1e-12)

    down = solve(4, site, tr)
    up = solve(site, 4, tr - down)
    return up + down + clock(site, tr - down - up) - clock(site, tr)


def prediction(row):
    """Predict a pass and preserve both light cones for signal projection."""
    site = "DSS-" + row["rx"]
    tr = row["et"]
    pred, tx, tb = travel(site, tr)
    err = equivalent(pred - independent(site, tr))
    if abs(err) > 0.01:
        raise ArithmeticError("two light-time solvers disagree")
    return dict(
        row,
        tx_et=tx,
        bounce_et=tb,
        computed_s=pred,
        check_m=err,
        prefit_m=equivalent(row["us"] * 1e-6 - pred),
    )
