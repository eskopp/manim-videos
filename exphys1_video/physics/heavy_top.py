"""Schwerer symmetrischer Kreisel (Lagrange): Präzession und Nutation.

theta: Winkel der Figurenachse zur Vertikalen, phi: Präzessionswinkel, psi: Eigenrotation.
I1: Trägheitsmoment um eine Querachse durch den Aufhängepunkt, I3: um die Figurenachse,
m g l: Gewichtskraft mal Abstand Massenmittelpunkt zu Aufhängepunkt.
"""

from dataclasses import dataclass

import numpy as np

G = 9.81


@dataclass
class Top:
    i1: float
    i3: float
    mass: float
    lever: float
    g: float = G

    @property
    def mgl(self):
        return self.mass * self.g * self.lever


def simple_precession_rate(top, omega3):
    """omega_P = m g r / (I omega) (Vorlesung, Kinderkreisel; waagerecht gilt M/(I omega))."""
    return top.mgl / (top.i3 * omega3)


def exact_precession_rates(top, omega3, theta):
    """Beide Wurzeln von I1 cos(theta) x^2 - I3 omega3 x + m g l = 0 (langsam, schnell)."""
    roots = np.roots([top.i1 * np.cos(theta), -top.i3 * omega3, top.mgl])
    return np.sort(roots.real)


def slow_precession_rate(top, omega3, theta):
    return exact_precession_rates(top, omega3, theta)[0]


def euler_matrix(theta, phi, psi):
    """Körper nach Raum: R = Rz(phi) Rx(theta) Rz(psi). Die dritte Spalte ist die Figurenachse."""

    def rz(a):
        return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])

    def rx(a):
        return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])

    return rz(phi) @ rx(theta) @ rz(psi)


@dataclass
class HeavyTopRun:
    t: np.ndarray
    theta: np.ndarray
    phi: np.ndarray
    psi: np.ndarray
    omega3: float
    top: Top

    def at(self, time):
        u = np.clip(time / (self.t[1] - self.t[0]), 0, len(self.t) - 1.000001)
        i = int(u)
        f = u - i
        mix = lambda arr: (1 - f) * arr[i] + f * arr[i + 1]  # noqa: E731
        return mix(self.theta), mix(self.phi), mix(self.psi)

    @property
    def axis(self):
        return np.stack(
            [
                np.sin(self.theta) * np.sin(self.phi),
                -np.sin(self.theta) * np.cos(self.phi),
                np.cos(self.theta),
            ],
            axis=1,
        )

    def energy(self):
        top = self.top
        thd = np.gradient(self.theta, self.t)
        phd = np.gradient(self.phi, self.t)
        kinetic = 0.5 * top.i1 * (thd**2 + phd**2 * np.sin(self.theta) ** 2)
        return kinetic + 0.5 * top.i3 * self.omega3**2 + top.mgl * np.cos(self.theta)


def simulate(top, omega3, theta0, phidot0, duration, dt=1 / 240, thetadot0=0.0):
    """Integriert theta; phi und psi folgen aus den erhaltenen Impulsen p_phi und p_psi."""
    p_psi = top.i3 * omega3
    p_phi = top.i1 * phidot0 * np.sin(theta0) ** 2 + p_psi * np.cos(theta0)

    def accel(theta, thd):
        s, c = np.sin(theta), np.cos(theta)
        phd = (p_phi - p_psi * c) / (top.i1 * s * s)
        return (top.i1 * phd**2 * s * c - p_psi * phd * s + top.mgl * s) / top.i1

    def phidot(theta):
        s, c = np.sin(theta), np.cos(theta)
        return (p_phi - p_psi * c) / (top.i1 * s * s)

    steps = int(round(duration / dt))
    theta, thd = theta0, thetadot0
    phi, psi = 0.0, 0.0
    ths, phs, pss = [theta], [phi], [psi]
    for _ in range(steps):
        k1t, k1v = thd, accel(theta, thd)
        k2t, k2v = thd + 0.5 * dt * k1v, accel(theta + 0.5 * dt * k1t, thd + 0.5 * dt * k1v)
        k3t, k3v = thd + 0.5 * dt * k2v, accel(theta + 0.5 * dt * k2t, thd + 0.5 * dt * k2v)
        k4t, k4v = thd + dt * k3v, accel(theta + dt * k3t, thd + dt * k3v)
        theta_new = theta + dt / 6 * (k1t + 2 * k2t + 2 * k3t + k4t)
        thd = thd + dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        phi_dot = 0.5 * (phidot(theta) + phidot(theta_new))
        psi_dot = omega3 - phi_dot * np.cos(0.5 * (theta + theta_new))
        theta = theta_new
        phi += dt * phi_dot
        psi += dt * psi_dot
        ths.append(theta)
        phs.append(phi)
        pss.append(psi)
    return HeavyTopRun(
        np.arange(steps + 1) * dt, np.array(ths), np.array(phs), np.array(pss), omega3, top
    )


def mean_precession_rate(run):
    """Mittlere Winkelgeschwindigkeit von phi über den gesamten Lauf."""
    return (run.phi[-1] - run.phi[0]) / (run.t[-1] - run.t[0])
