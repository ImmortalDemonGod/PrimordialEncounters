"""Differential IAS15 control in the ecliptic J2000 frame, AU and days."""

import json

import numpy as np
import rebound
import spiceypy as sp

from .light_time import GM, state

AU = 149597870.7
DAY = 86400.0
EPOCH = (2450386.5 - 2451545.0) * DAY
GMS = (
    GM,
    22031.868551,
    324858.592,
    403503.235625,
    42828.375816,
    126712764.1,
    37940584.8418,
    5794556.4,
    6836527.1,
    975.50,
)


def particle(sim, mass, six):
    """Add one body in the frozen barycentric frame."""
    x, y, z, vx, vy, vz = six
    sim.add(m=mass, x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)


def initial(root):
    """Load 10 planetary states and the two Horizons asteroid vectors."""
    sim = rebound.Simulation()
    sim.integrator = "ias15"
    sim.G = GM * DAY**2 / AU**3
    for body, gm in zip([10, *range(1, 10)], GMS, strict=True):
        six = sp.spkezr(str(body), EPOCH, "ECLIPJ2000", "NONE", "0")[0] / AU
        six[3:] *= DAY
        particle(sim, gm / GM, six)
    for number in (1, 4):
        data = json.loads((root / f"sb{number}.json").read_text())
        gm = next(float(x["value"]) for x in data["phys_par"] if x["name"] == "GM")
        line = (
            (root / f"ast{number}.txt")
            .read_text()
            .split("$$SOE")[1]
            .strip()
            .splitlines()[0]
        )
        particle(sim, gm / GM, list(map(float, line.split(",")[2:8])))
    return sim


def launch(base, start, cfg):
    """Insert one perturber at the physical launch time with no extra kick."""
    sim = base.copy()
    sim.integrate(start)
    alpha = cfg["impact_au"] / 450.0
    speed = cfg["speed_kms"] * DAY / AU
    mass = cfg["mass_g"] * 1e-3 * 6.67430e-20 / GM
    particle(
        sim,
        mass,
        [0.0, 0.0, 450.0, -speed * np.sin(alpha), 0.0, -speed * np.cos(alpha)],
    )
    return sim


def aim(base, cfg):
    """Refine launch epoch using the radial minimum relative to the Sun."""
    target = (sp.str2et(cfg["epoch_utc"]) - EPOCH) / DAY
    start = target - 450 * AU / (cfg["speed_kms"] * DAY)
    for _ in range(8):
        trial = launch(base, start, cfg)
        trial.integrate(target)
        diff = trial.particles[12] - trial.particles[0]
        correction = np.dot(diff.xyz, diff.vxyz) / np.dot(diff.vxyz, diff.vxyz)
        if abs(correction) < 1e-5:
            return start, {
                "target_day": target,
                "launch_day": start,
                "error_s": float(correction * DAY),
                "perihelion_au": float(np.linalg.norm(diff.xyz)),
            }
        start += correction
    raise ArithmeticError("aim failed")


def displacements(root, cfg, rows):
    """Integrate identical epochs for both arms and rotate differences to J2000."""
    base = initial(root)
    start, report = aim(base, cfg)
    fly = launch(base, start, cfg)
    base.integrate(start)
    rot = sp.pxform("ECLIPJ2000", "J2000", EPOCH)
    events = sorted(
        {
            (r[k], i)
            for r in rows
            for k, i in (("tx_et", 3), ("bounce_et", 4), ("et", 3))
        }
    )
    offsets = {}
    for et, i in events:
        for sim in (base, fly):
            sim.integrate((et - EPOCH) / DAY)
        offsets[et] = (
            rot @ (np.array(fly.particles[i].xyz) - base.particles[i].xyz) * AU * 1000
        )
    return offsets, report


def template(root, cfg, rows):
    """Project Earth system translation and Mars shift onto both measured legs."""
    offsets, report = displacements(root, cfg, rows)
    values = []
    for r in rows:
        site = "DSS-" + r["rx"]
        tb = r["bounce_et"]
        mars = state(4, tb)[:3]

        def change(t, mars=mars, site=site, tb=tb):
            ray = mars - state(site, t)[:3]
            return ray @ (offsets[tb] - offsets[t]) / np.linalg.norm(ray)

        values.append((change(r["tx_et"]) + change(r["et"])) / 2)
    return np.array(values), report
