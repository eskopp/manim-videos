"""Elastizität eines isotropen Körpers: E, G, K, kappa, mu und das Spannungs-Dehnungs-Diagramm."""

import numpy as np


def stress(force, area):
    return force / area


def strain(delta_length, length):
    return delta_length / length


def elongation(force, length, area, modulus):
    return force * length / (area * modulus)


def poisson_ratio(rel_thickness_change, rel_length_change):
    return -rel_thickness_change / rel_length_change


def volume_change_exact(eps, mu):
    """Relative Volumenänderung eines Stabes mit Dehnung eps und Querkontraktion mu (exakt)."""
    return (1 + eps) * (1 - mu * eps) ** 2 - 1


def volume_change_linear(eps, mu):
    return (1 - 2 * mu) * eps


def shear_modulus(modulus, mu):
    return modulus / (2 * (1 + mu))


def bulk_modulus(modulus, mu):
    return modulus / (3 * (1 - 2 * mu))


def compressibility(modulus, mu):
    return 3 * (1 - 2 * mu) / modulus


def spring_constant(modulus, area, length):
    return modulus * area / length


def schematic_curve(eps, modulus=1.0, eps_prop=0.4, eps_yield=0.7, hardening=0.12):
    """Schematische Spannungs-Dehnungs-Kurve (eigenes Modell, nicht die Folie).

    Linear bis zur Proportionalitätsgrenze, dann sanfte Krümmung bis zur Fließgrenze, danach
    flacher Anstieg. Stetig differenzierbar an der Proportionalitätsgrenze.
    """
    eps = np.asarray(eps, dtype=float)
    sigma_p = modulus * eps_prop
    out = np.empty_like(eps)
    lin = eps <= eps_prop
    out[lin] = modulus * eps[lin]
    span = eps_yield - eps_prop
    x = np.clip((eps[~lin] - eps_prop) / span, 0, None)
    knee = sigma_p + modulus * span * (1 - np.exp(-x))
    tail = hardening * modulus * np.clip(eps[~lin] - eps_yield, 0, None)
    out[~lin] = knee + tail
    return out
