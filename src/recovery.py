"""Score a hidden pair with a fixed nuisance fit and no truth metadata."""

import numpy as np


def design(rows):
    """Two mission intercepts and station differences with first site fixed."""
    sites = sorted({r["rx"] for r in rows})
    x = np.array(
        [
            [r["mission"] == m for m in ("5", "6")] + [r["rx"] == s for s in sites[1:]]
            for r in rows
        ],
        float,
    )
    if np.linalg.matrix_rank(x) != x.shape[1]:
        raise ValueError("nuisance design is rank deficient")
    return x


def residual(y, x):
    """Eliminate nuisance terms at the same frozen weights in both hypotheses."""
    coef = np.linalg.lstsq(x, y, rcond=None)[0]
    return y - x @ coef, coef


def score(y, template, x, sigma):
    """One nonnegative amplitude after refitting nuisance terms."""
    if sigma <= 0 or not all(np.isfinite(z).all() for z in (x, y, template, sigma)):
        raise ValueError("invalid input")
    base, coef = residual(y, x)
    h, _ = residual(template, x)
    norm = np.linalg.norm(h)
    if norm < 1e-10:
        raise ValueError("unidentifiable signal")
    amp = max(0.0, float(h @ base / (norm**2)))
    fitted, alt = residual(y - amp * template, x)
    return {
        "amplitude": amp,
        "uncertainty": sigma / norm,
        "delta_chi2": float((base @ base - fitted @ fitted) / sigma**2),
        "nuisance": coef.tolist(),
        "alternative": alt.tolist(),
        "pre_norm": float(np.linalg.norm(template)),
        "post_norm": float(norm),
        "residual_m": base.tolist(),
        "alternative_m": fitted.tolist(),
    }
