"""Erde als symmetrischer Kreisel: Drehmoment von Sonne und Mond auf den Äquatorwulst.

M = 3 G M_k / r^3 (C - A) (s . n) (s x n) mit s: Einheitsvektor zum Himmelskörper, n: Erdachse.
Zahlen nach Williams (1994) und IAU-Konstanten, nur für die Größenordnung und Tests.
"""

import numpy as np

YEAR = 365.256363 * 86400.0
SIDEREAL_DAY = 86164.0905
OMEGA = 2 * np.pi / SIDEREAL_DAY
OBLIQUITY = np.radians(23.439281)
DYNAMICAL_ELLIPTICITY = 0.0032737634
GM_SUN = 1.32712440018e20
GM_MOON = 4.9028e12
AU = 1.495978707e11
MOON_DISTANCE = 3.844e8
ARCSEC = np.pi / 648000.0


def bulge_torque(to_body, axis, gm, distance, ellipticity=DYNAMICAL_ELLIPTICITY, c_moment=1.0):
    """Drehmoment je Trägheitsmoment C: (C - A) = ellipticity * C."""
    s = np.asarray(to_body, dtype=float)
    n = np.asarray(axis, dtype=float)
    return 3 * gm / distance**3 * ellipticity * c_moment * (s @ n) * np.cross(s, n)


def solar_declination(longitude, obliquity=OBLIQUITY):
    return np.arcsin(np.sin(obliquity) * np.sin(longitude))


def torque_over_year(longitudes, obliquity=OBLIQUITY):
    """Betrag des Sonnendrehmoments in Einheiten von 3 G M (C - A) / (2 r^3): sin(2 delta)."""
    return np.abs(np.sin(2 * solar_declination(longitudes, obliquity)))


def mean_precession_rate(gm, distance, omega=OMEGA, obliquity=OBLIQUITY, ellipticity=None):
    """Mittlere Präzessionsrate (rad/s, Betrag) durch einen Himmelskörper auf kreisförmiger Bahn."""
    h = DYNAMICAL_ELLIPTICITY if ellipticity is None else ellipticity
    return 1.5 * gm / distance**3 * h * np.cos(obliquity) / omega


def to_arcsec_per_year(rate):
    return rate * YEAR / ARCSEC


def period_years(rate):
    return 2 * np.pi / rate / YEAR


def integrate_axis(gm, distance, years, steps_per_year=2000, orbit_inclination=0.0):
    """Erdachse n unter dem Drehmoment eines Körpers auf kreisförmiger Bahn in der Ekliptik.

    dn/dt = M / (C omega). Rückgabe: Zeiten und Achsenvektoren. Ekliptikpol ist z.
    """
    n_orbit = np.sqrt(gm / distance**3)
    steps = int(years * steps_per_year)
    dt = years * YEAR / steps
    n = np.array([np.sin(OBLIQUITY), 0.0, np.cos(OBLIQUITY)])

    def rhs(time, vec):
        lon = n_orbit * time
        s = np.array([np.cos(lon), np.sin(lon), 0.0])
        return bulge_torque(s, vec, gm, distance) / OMEGA

    ts, ns = [0.0], [n.copy()]
    for i in range(steps):
        t0 = i * dt
        k1 = rhs(t0, n)
        k2 = rhs(t0 + dt / 2, n + dt / 2 * k1)
        k3 = rhs(t0 + dt / 2, n + dt / 2 * k2)
        k4 = rhs(t0 + dt, n + dt * k3)
        n = n + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        n = n / np.linalg.norm(n)
        ts.append((i + 1) * dt)
        ns.append(n.copy())
    return np.array(ts), np.array(ns)


def azimuth_change(axis_vectors):
    """Umlaufwinkel der Achse um den Ekliptikpol (z), entfaltet, in rad."""
    azimuth = np.unwrap(np.arctan2(axis_vectors[:, 1], axis_vectors[:, 0]))
    return azimuth - azimuth[0]


def angle_between_axes(azimuth_delta, obliquity=OBLIQUITY):
    """Räumlicher Winkel zwischen zwei Achsenrichtungen auf dem Kegel (Halbwinkel obliquity)."""
    return 2 * np.arcsin(np.sin(obliquity) * np.abs(np.sin(azimuth_delta / 2)))
