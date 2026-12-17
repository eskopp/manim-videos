"""Chemie des Claus-Videos: Gleichungen, Moleküle, Gasströme und Geräte.

Die Reaktionsgleichungen stehen als Zahlen in REACTIONS. Die Bilder und die Tests lesen sie von hier,
so können Gleichung, Molekülbild und Bilanz nicht auseinanderlaufen.
"""

from fractions import Fraction as F

from manim import *

from claus_video.theme import *

COMPOSITION = {
    "H2S": {"H": 2, "S": 1},
    "O2": {"O": 2},
    "SO2": {"S": 1, "O": 2},
    "H2O": {"H": 2, "O": 1},
    "S8": {"S": 8},
}


class Reaction:
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def atoms(self, side):
        total = {}
        for species, count in side.items():
            for atom, number in COMPOSITION[species].items():
                total[atom] = total.get(atom, 0) + count * number
        return total

    def balanced(self):
        return self.atoms(self.left) == self.atoms(self.right)

    def scaled(self, factor):
        return Reaction(
            {k: v * factor for k, v in self.left.items()},
            {k: v * factor for k, v in self.right.items()},
        )


STAGE1 = Reaction({"H2S": F(1), "O2": F(3, 2)}, {"SO2": F(1), "H2O": F(1)})
STAGE2 = Reaction({"H2S": F(2), "SO2": F(1)}, {"S8": F(3, 8), "H2O": F(2)})
TOTAL = Reaction({"H2S": F(3), "O2": F(3, 2)}, {"S8": F(3, 8), "H2O": F(3)})

OXIDATION_NUMBER_OF_S = {"H2S": -2, "SO2": 4, "S8": 0}


def oxidation_number_of_sulfur(species):
    """Oxidationszahl von S aus den Regeln: H +1, O -2, Summe 0, Element 0."""
    composition = COMPOSITION[species]
    if "S" not in composition:
        raise ValueError(species)
    others = composition.get("H", 0) * 1 + composition.get("O", 0) * -2
    return F(-others, composition["S"])


def coefficient_tex(count):
    count = F(count)
    if count == 1:
        return ""
    if count.denominator == 1:
        return f"{count.numerator}\\,"
    return f"\\tfrac{{{count.numerator}}}{{{count.denominator}}}\\,"


def term(species, count=1, scale=1.0):
    return tex(coefficient_tex(count) + SPECIES_TEX[species], SPECIES_COLOR[species], scale)


class Equation(VGroup):
    """Gleichung aus einzelnen Termen, damit sich Terme getrennt bewegen und ausblenden lassen."""

    def __init__(self, items, scale=1.0, buff=0.22):
        self.items = []
        for kind, count in items:
            if kind in SPECIES_TEX:
                self.items.append(term(kind, count, scale))
            elif kind == "+":
                self.items.append(tex("+", TEXT, scale))
            elif kind == "->":
                self.items.append(tex(r"\rightarrow", TEXT, scale))
            elif kind == "<->":
                self.items.append(tex(r"\rightleftharpoons", TEXT, scale))
            else:
                raise ValueError(kind)
        super().__init__(*self.items)
        self.arrange(RIGHT, buff=buff)


def equation_of(reaction, scale=1.0):
    items = []
    for side_index, side in enumerate((reaction.left, reaction.right)):
        if side_index == 1:
            items.append(("->", 1))
        for k, (species, count) in enumerate(side.items()):
            if k > 0:
                items.append(("+", 1))
            items.append((species, count))
    return Equation(items, scale)


# ------------------------------------------------------------------ Atome und Moleküle

RADIUS = {"S": 0.30, "O": 0.24, "H": 0.15}
DARK = {"S": "#a07a00", "O": "#8c2b2f", "H": "#8d96a6"}


def atom(symbol, k=1.0):
    circle = Circle(
        radius=RADIUS[symbol] * k,
        color=DARK[symbol],
        fill_color=ATOM_COLOR[symbol],
        fill_opacity=1,
        stroke_width=2,
    )
    parts = [circle]
    if symbol != "H":
        parts.append(Text(symbol, font_size=max(10, int(26 * k)), color="#1a1a1a", weight=BOLD))
    group = VGroup(*parts)
    group.symbol = symbol
    return group


def bond_lines(a, b, double=False, k=1.0):
    p, q = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    direction = (q - p) / np.linalg.norm(q - p)
    normal = np.array([-direction[1], direction[0], 0.0])
    offsets = (-0.045 * k, 0.045 * k) if double else (0.0,)
    return [
        Line(p + normal * o, q + normal * o, color=TEXT, stroke_width=max(2, 5 * k))
        for o in offsets
    ]


class Molecule(VGroup):
    """Molekülmodell: .atoms (Liste von Atomgruppen), .bonds (VGroup der Bindungen)."""

    def __init__(self, species, k=1.0):
        self.species = species
        self.k = k
        centers, symbols, links = self._geometry(species, k)
        bonds = VGroup()
        for i, j, double in links:
            bonds.add(*bond_lines(centers[i], centers[j], double, k))
        self.atoms = []
        for center, symbol in zip(centers, symbols):
            mob = atom(symbol, k)
            mob.move_to(center)
            self.atoms.append(mob)
        self.bonds = bonds
        super().__init__(bonds, *self.atoms)
        self.move_to(ORIGIN)

    @staticmethod
    def _geometry(species, k):
        def bent(length, angle_deg):
            half = np.radians(angle_deg / 2)
            return [
                np.array([-length * np.sin(half), -length * np.cos(half), 0.0]) * k,
                np.array([length * np.sin(half), -length * np.cos(half), 0.0]) * k,
            ]

        if species == "H2S":
            left, right = bent(0.80, 92.1)
            return [ORIGIN * k, left, right], ["S", "H", "H"], [(0, 1, False), (0, 2, False)]
        if species == "H2O":
            left, right = bent(0.62, 104.5)
            return [ORIGIN * k, left, right], ["O", "H", "H"], [(0, 1, False), (0, 2, False)]
        if species == "SO2":
            left, right = bent(0.85, 119.5)
            return [ORIGIN * k, left, right], ["S", "O", "O"], [(0, 1, True), (0, 2, True)]
        if species == "O2":
            return (
                [np.array([-0.3, 0, 0]) * k, np.array([0.3, 0, 0]) * k],
                ["O", "O"],
                [(0, 1, True)],
            )
        raise ValueError(species)


def s8_positions(radius=1.0):
    """Kronenform in Schrägansicht: Atome abwechselnd über und unter der Ringebene."""
    points = []
    for i in range(8):
        angle = 2 * np.pi * i / 8
        height = 0.33 * radius * (1 if i % 2 == 0 else -1)
        points.append(np.array([radius * np.cos(angle), 0.5 * radius * np.sin(angle) + height, 0]))
    return points


class S8Ring(VGroup):
    def __init__(self, radius=1.0, k=1.0):
        self.centers = s8_positions(radius)
        bonds = VGroup(
            *[
                Line(self.centers[i], self.centers[(i + 1) % 8], color=TEXT, stroke_width=4)
                for i in range(8)
            ]
        )
        self.atoms = []
        for center in self.centers:
            mob = atom("S", k)
            mob.move_to(center)
            self.atoms.append(mob)
        self.bonds = bonds
        super().__init__(bonds, *self.atoms)


def assign_atoms(reactants, products):
    """Ordnet jedem Atom der Produkte ein Atom der Ausgangsstoffe mit gleichem Symbol zu."""
    pool = {}
    for molecule in reactants:
        for mob in molecule.atoms:
            pool.setdefault(mob.symbol, []).append(mob)
    pairs = []
    for molecule in products:
        for target in molecule.atoms:
            pairs.append((pool[target.symbol].pop(0), target))
    leftover = [m for queue in pool.values() for m in queue]
    if leftover:
        raise ValueError("Atome der Ausgangsstoffe bleiben übrig")
    return pairs
