"""Kreisel unter Zwang (gefesselter Kreisel, Folie 86): Figurenachse A, drehbare Achse B, Plattform C.

Die Plattform dreht mit konstantem Omega um die Achse C (z). Die Achse B ist in der Plattform fest
und schließt den Winkel gamma mit C ein. Die Figurenachse A steht senkrecht auf B und dreht sich
um B mit dem Winkel phi. Der Rotor dreht schnell um A, seine Komponente s der Winkelgeschwindigkeit
längs A ist erhalten. Aus der Lagrange-Funktion folgt
    I_t phi'' = I_s s Omega sin(gamma) sin(phi) + I_t Omega^2 sin^2(gamma) sin(phi) cos(phi) - c phi'.
Gleichgewichte sind phi = 0 und phi = pi. Stabil ist phi = pi: A zeigt dort gleichsinnig zu C.
"""

from dataclasses import dataclass

import numpy as np


@dataclass
class Gyro:
    i_s: float
    i_t: float
    spin: float
    platform: float
    gamma: float
    damping: float = 0.0

    def accel(self, phi, phid):
        sg = np.sin(self.gamma)
        drive = self.i_s * self.spin * self.platform * sg * np.sin(phi)
        centrifugal = self.i_t * self.platform**2 * sg**2 * np.sin(phi) * np.cos(phi)
        return (drive + centrifugal - self.damping * phid) / self.i_t

    def potential(self, phi):
        sg = np.sin(self.gamma)
        return (
            self.i_s * self.spin * self.platform * sg * np.cos(phi)
            - 0.5 * self.i_t * (self.platform * sg * np.sin(phi)) ** 2
        )

    def jacobi_integral(self, phi, phid):
        return 0.5 * self.i_t * phid**2 + self.potential(phi)

    def small_oscillation_frequency(self):
        """Kreisfrequenz der kleinen Schwingung um phi = pi (nan, falls instabil)."""
        sg = np.sin(self.gamma)
        k = (
            self.i_s * self.spin * self.platform * sg - self.i_t * (self.platform * sg) ** 2
        ) / self.i_t
        return np.sqrt(k) if k > 0 else float("nan")

    def figure_axis_in_platform(self, phi):
        """Richtung der Figurenachse A im Plattformsystem (z entlang C, B in der x-z-Ebene)."""
        e1 = np.array([np.cos(self.gamma), 0.0, -np.sin(self.gamma)])
        e2 = np.array([0.0, 1.0, 0.0])
        return np.cos(phi) * e1 + np.sin(phi) * e2

    def swivel_axis_in_platform(self):
        return np.array([np.sin(self.gamma), 0.0, np.cos(self.gamma)])


@dataclass
class GyroRun:
    t: np.ndarray
    phi: np.ndarray
    phid: np.ndarray
    gyro: Gyro

    def at(self, time):
        u = np.clip(time / (self.t[1] - self.t[0]), 0, len(self.t) - 1.000001)
        i = int(u)
        f = u - i
        return (1 - f) * self.phi[i] + f * self.phi[i + 1]


def simulate(gyro, phi0, duration, dt=1 / 240, phid0=0.0):
    steps = int(round(duration / dt))
    phi, phid = phi0, phid0
    phis, phids = [phi], [phid]
    for _ in range(steps):
        k1p, k1v = phid, gyro.accel(phi, phid)
        k2p, k2v = phid + 0.5 * dt * k1v, gyro.accel(phi + 0.5 * dt * k1p, phid + 0.5 * dt * k1v)
        k3p, k3v = phid + 0.5 * dt * k2v, gyro.accel(phi + 0.5 * dt * k2p, phid + 0.5 * dt * k2v)
        k4p, k4v = phid + dt * k3v, gyro.accel(phi + dt * k3p, phid + dt * k3v)
        phi += dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        phid += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        phis.append(phi)
        phids.append(phid)
    return GyroRun(np.arange(steps + 1) * dt, np.array(phis), np.array(phids), gyro)
