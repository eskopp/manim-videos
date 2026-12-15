"""Starrer Körper ohne äußeres Drehmoment: Eulersche Gleichungen und Orientierung.

Konventionen der Vorlesung: Hauptachsen a, b, c mit I_a <= I_b <= I_c, Winkelgeschwindigkeit
im körperfesten Hauptachsensystem. Die Orientierung ist ein Quaternion q (Körper nach Raum).
"""

from dataclasses import dataclass

import numpy as np


def euler_rhs(w, inertia):
    """Zeitableitung von (w_a, w_b, w_c) für M = 0: I_a w_a' = (I_b - I_c) w_b w_c usw."""
    wa, wb, wc = w
    ia, ib, ic = inertia
    return np.array([(ib - ic) / ia * wb * wc, (ic - ia) / ib * wc * wa, (ia - ib) / ic * wa * wb])


def quat_mul(p, q):
    pw, px, py, pz = p
    qw, qx, qy, qz = q
    return np.array(
        [
            pw * qw - px * qx - py * qy - pz * qz,
            pw * qx + px * qw + py * qz - pz * qy,
            pw * qy - px * qz + py * qw + pz * qx,
            pw * qz + px * qy - py * qx + pz * qw,
        ]
    )


def quat_to_matrix(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array(
        [
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
        ]
    )


def matrix_to_quat(m):
    trace = np.trace(m)
    if trace > 0:
        s = 2 * np.sqrt(trace + 1)
        q = [s / 4, (m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s]
    else:
        i = int(np.argmax(np.diag(m)))
        j, k = (i + 1) % 3, (i + 2) % 3
        s = 2 * np.sqrt(m[i, i] - m[j, j] - m[k, k] + 1)
        q = [0.0, 0.0, 0.0, 0.0]
        q[0] = (m[k, j] - m[j, k]) / s
        q[1 + i] = s / 4
        q[1 + j] = (m[j, i] + m[i, j]) / s
        q[1 + k] = (m[k, i] + m[i, k]) / s
    q = np.array(q)
    return q / np.linalg.norm(q)


def dissipation_term(w, inertia, damping):
    """Zeitableitung von w durch innere Reibung: erhält |L|, senkt die Energie (Modell)."""
    angular = np.asarray(inertia) * w
    norm2 = angular @ angular
    if damping == 0.0 or norm2 == 0.0:
        return np.zeros(3)
    return damping * np.cross(angular, np.cross(angular, w)) / norm2 / np.asarray(inertia)


@dataclass
class Trajectory:
    t: np.ndarray
    w: np.ndarray
    q: np.ndarray
    inertia: np.ndarray

    @property
    def rotation(self):
        return np.array([quat_to_matrix(q) for q in self.q])

    @property
    def angular_momentum_body(self):
        return self.w * self.inertia

    @property
    def angular_momentum_space(self):
        return np.einsum("nij,nj->ni", self.rotation, self.angular_momentum_body)

    @property
    def energy(self):
        return 0.5 * np.sum(self.inertia * self.w**2, axis=1)

    def at(self, time):
        """Linear interpolierte Werte (w, q) zum Zeitpunkt time."""
        u = np.clip(time / (self.t[1] - self.t[0]), 0, len(self.t) - 1.000001)
        i = int(u)
        f = u - i
        w = (1 - f) * self.w[i] + f * self.w[i + 1]
        q = (1 - f) * self.q[i] + f * self.q[i + 1]
        return w, q / np.linalg.norm(q)


def integrate(inertia, w0, duration, dt=1 / 240, q0=None, damping=0.0):
    """Runge-Kutta 4 für Eulersche Gleichungen und Orientierung. Rückgabe: Trajectory."""
    inertia = np.asarray(inertia, dtype=float)
    steps = int(round(duration / dt))
    w = np.asarray(w0, dtype=float)
    q = np.array([1.0, 0.0, 0.0, 0.0]) if q0 is None else np.asarray(q0, dtype=float)
    ws, qs = [w.copy()], [q.copy()]

    def rhs(wv, qv):
        dw = euler_rhs(wv, inertia) + dissipation_term(wv, inertia, damping)
        dq = 0.5 * quat_mul(qv, np.array([0.0, *wv]))
        return dw, dq

    for _ in range(steps):
        k1w, k1q = rhs(w, q)
        k2w, k2q = rhs(w + 0.5 * dt * k1w, q + 0.5 * dt * k1q)
        k3w, k3q = rhs(w + 0.5 * dt * k2w, q + 0.5 * dt * k2q)
        k4w, k4q = rhs(w + dt * k3w, q + dt * k3q)
        w = w + dt / 6 * (k1w + 2 * k2w + 2 * k3w + k4w)
        q = q + dt / 6 * (k1q + 2 * k2q + 2 * k3q + k4q)
        q = q / np.linalg.norm(q)
        ws.append(w.copy())
        qs.append(q.copy())
    return Trajectory(np.arange(steps + 1) * dt, np.array(ws), np.array(qs), inertia)


def abc_factors(inertia):
    """Hilfsgrößen A, B, C der Stabilitätsanalyse (alle <= 0 für I_a <= I_b <= I_c)."""
    ia, ib, ic = inertia
    return (ib - ic) / ia, (ia - ic) / ib, (ia - ib) / ic


def small_oscillation_rate(inertia, axis, omega):
    """Fall 1 und 3: Kreisfrequenz der kleinen Störung. Fall 2: Wachstumsrate (positiv)."""
    a, b, c = abc_factors(inertia)
    if axis == "a":
        return np.sqrt(b * c) * abs(omega)
    if axis == "b":
        return np.sqrt(a * c) * abs(omega)
    return np.sqrt(a * b) * abs(omega)


def cuboid_inertia(mass, x, y, z):
    """Hauptträgheitsmomente eines Quaders mit den Kanten x, y, z, aufsteigend sortiert,
    und die zugehörigen Kantenlängen (Achse parallel zur jeweiligen Kante)."""
    about = [mass * (y * y + z * z) / 12, mass * (x * x + z * z) / 12, mass * (x * x + y * y) / 12]
    order = np.argsort(about)
    return np.array(about)[order], np.array([x, y, z])[order]


def symmetric_top_cones(i_a, i_c, w_perp, w_c):
    """Nutation des drehmomentfreien symmetrischen Kreisels (Tafel der Vorlesung).

    Omega: Kreisfrequenz im Körpersystem, alpha: Figurenachse zu L, beta: w zur Figurenachse.
    """
    omega = (i_c - i_a) / i_a * w_c
    tan_beta = w_perp / w_c
    alpha = np.arctan(i_a / i_c * tan_beta)
    beta = np.arctan(tan_beta)
    return omega, alpha, beta


def polhode(inertia, direction, duration, dt=1 / 120):
    """Bahn der Spitze von L im Körpersystem (Schnitt von Drehimpulskugel und Energieellipsoid)."""
    inertia = np.asarray(inertia, dtype=float)
    direction = np.asarray(direction, dtype=float)
    traj = integrate(inertia, direction / inertia, duration, dt)
    return traj.angular_momentum_body
