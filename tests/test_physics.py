import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from exphys1_video.physics import constrained_gyro, earth, elasticity, heavy_top, rigid_body  # noqa


class RigidBodyTests(unittest.TestCase):
    inertia = np.array([1.0, 2.0, 3.0])

    def test_invariants_over_long_run(self):
        traj = rigid_body.integrate(self.inertia, [0.2, 4.0, 0.3], 60.0, 1 / 240)
        l2 = np.sum(traj.angular_momentum_body**2, axis=1)
        self.assertLess(np.ptp(l2) / l2[0], 1e-9)
        self.assertLess(np.ptp(traj.energy) / traj.energy[0], 1e-9)
        self.assertLess(np.abs(np.linalg.norm(traj.q, axis=1) - 1).max(), 1e-12)

    def test_angular_momentum_constant_in_space(self):
        traj = rigid_body.integrate(self.inertia, [0.2, 4.0, 0.3], 30.0, 1 / 240)
        space = traj.angular_momentum_space
        self.assertLess(np.abs(space - space[0]).max(), 1e-8)

    def test_stable_axes_oscillate_with_linear_theory(self):
        wa = 10.0
        traj = rigid_body.integrate(self.inertia, [wa, 1e-3, 0.0], 20.0, 1 / 480)
        sign_changes = np.where(np.diff(np.sign(traj.w[:, 1])) != 0)[0]
        half = np.diff(traj.t[sign_changes]).mean()
        omega_numeric = np.pi / half
        omega_theory = rigid_body.small_oscillation_rate(self.inertia, "a", wa)
        self.assertAlmostEqual(omega_numeric / omega_theory, 1.0, delta=2e-3)
        self.assertLess(np.abs(traj.w[:, 0] - wa).max(), 1e-3)

    def test_third_axis_is_stable(self):
        traj = rigid_body.integrate(self.inertia, [1e-3, 0.0, 10.0], 20.0, 1 / 480)
        self.assertLess(np.abs(traj.w[:, :2]).max(), 2e-3)
        omega_theory = rigid_body.small_oscillation_rate(self.inertia, "c", 10.0)
        sign_changes = np.where(np.diff(np.sign(traj.w[:, 0])) != 0)[0]
        omega_numeric = np.pi / np.diff(traj.t[sign_changes]).mean()
        self.assertAlmostEqual(omega_numeric / omega_theory, 1.0, delta=2e-3)

    def test_middle_axis_grows_like_cosh(self):
        wb = 10.0
        traj = rigid_body.integrate(self.inertia, [1e-6, wb, 0.0], 1.0, 1 / 960)
        rate = rigid_body.small_oscillation_rate(self.inertia, "b", wb)
        factor = traj.w[-1, 0] / 1e-6
        self.assertAlmostEqual(factor / np.cosh(rate), 1.0, delta=2e-3)
        self.assertAlmostEqual(factor, 160.83, delta=0.05)

    def test_middle_axis_never_settles_on_axis_a(self):
        traj = rigid_body.integrate(self.inertia, [1e-3, 1.0, 0.0], 60.0, 1 / 240)
        share = traj.w[:, 0] ** 2 / np.sum(traj.w**2, axis=1)
        self.assertAlmostEqual(share.max(), 0.75, delta=0.01)
        self.assertLess(share[-1:].max(), 0.76)
        flips = np.sum(np.diff(np.sign(traj.w[:, 1])) != 0)
        self.assertGreaterEqual(flips, 1)

    def test_abc_factors_are_nonpositive_and_match_lecture_example(self):
        a, b, c = rigid_body.abc_factors(self.inertia)
        self.assertTrue(a <= 0 and b <= 0 and c <= 0)
        self.assertAlmostEqual(a, -1.0)
        self.assertAlmostEqual(b, -1.0)
        self.assertAlmostEqual(c, -1.0 / 3)

    def test_dissipation_conserves_L_and_ends_at_axis_c(self):
        traj = rigid_body.integrate(self.inertia, [0.5, 3.0, 0.5], 400.0, 1 / 60, damping=0.05)
        l2 = np.sum(traj.angular_momentum_body**2, axis=1)
        self.assertLess(np.ptp(l2) / l2[0], 1e-6)
        energy = traj.energy
        self.assertTrue(np.all(np.diff(energy) <= 1e-9))
        final = np.abs(traj.angular_momentum_body[-1])
        self.assertGreater(final[2] / np.linalg.norm(final), 0.999)

    def test_cuboid_inertia_matches_script_example(self):
        inertia, edges = rigid_body.cuboid_inertia(1.0, 0.1, 0.2, 0.3)
        np.testing.assert_allclose(inertia, [0.05 / 12, 0.1 / 12, 0.13 / 12])
        np.testing.assert_allclose(edges, [0.3, 0.2, 0.1])
        a, b, c = rigid_body.abc_factors(inertia)
        self.assertAlmostEqual(a, -0.6, places=3)
        self.assertAlmostEqual(b, -0.8, places=3)
        self.assertAlmostEqual(c, -0.3846, places=3)

    def test_symmetric_top_cones_match_numerics(self):
        i_a, i_c = 1.0, 1.5
        w_perp, w_c = 0.6, 5.0
        omega, alpha, beta = rigid_body.symmetric_top_cones(i_a, i_c, w_perp, w_c)
        traj = rigid_body.integrate([i_a, i_a, i_c], [w_perp, 0.0, w_c], 10.0, 1 / 480)
        self.assertAlmostEqual(np.hypot(traj.w[:, 0], traj.w[:, 1]).std(), 0.0, places=7)
        phase = np.unwrap(np.arctan2(traj.w[:, 1], traj.w[:, 0]))
        measured = (phase[-1] - phase[0]) / traj.t[-1]
        self.assertAlmostEqual(measured, omega, places=4)
        figure = traj.rotation[:, :, 2]
        space_l = traj.angular_momentum_space
        unit_l = space_l / np.linalg.norm(space_l, axis=1)[:, None]
        angle = np.arccos(np.clip(np.sum(figure * unit_l, axis=1), -1, 1))
        self.assertAlmostEqual(angle.std(), 0.0, places=6)
        self.assertAlmostEqual(angle.mean(), alpha, places=6)
        self.assertLess(alpha, beta)

    def test_polhodes_stay_on_sphere_and_energy_ellipsoid(self):
        direction = np.array([0.2, 0.9, 0.3])
        direction = direction / np.linalg.norm(direction)
        curve = rigid_body.polhode(self.inertia, direction, 20.0)
        self.assertLess(np.ptp(np.linalg.norm(curve, axis=1)), 1e-9)
        ellipsoid = np.sum(curve**2 / self.inertia, axis=1)
        self.assertLess(np.ptp(ellipsoid), 1e-9)


class HeavyTopTests(unittest.TestCase):
    wheel = heavy_top.Top(i1=0.18, i3=0.12, mass=3.0, lever=0.20)

    def test_script_example_wheel(self):
        omega3 = 2 * np.pi * 5.0
        rate = heavy_top.simple_precession_rate(self.wheel, omega3)
        self.assertAlmostEqual(rate, 1.56, places=2)
        self.assertAlmostEqual(self.wheel.mgl, 5.886, places=3)

    def test_precession_rate_halves_for_double_spin(self):
        a = heavy_top.simple_precession_rate(self.wheel, 30.0)
        b = heavy_top.simple_precession_rate(self.wheel, 60.0)
        self.assertAlmostEqual(a / b, 2.0)

    def test_exact_root_matches_script_numbers(self):
        top = heavy_top.Top(i1=0.02, i3=0.01, mass=1.0, lever=0.1)
        rate = heavy_top.slow_precession_rate(top, 2 * np.pi * 50, np.radians(40))
        self.assertAlmostEqual(rate, 0.3127, places=4)
        self.assertAlmostEqual(heavy_top.simple_precession_rate(top, 2 * np.pi * 50), 0.3123, 4)

    def test_steady_precession_keeps_theta_and_matches_rate(self):
        omega3 = 80.0
        theta = np.radians(60)
        rate = heavy_top.slow_precession_rate(self.wheel, omega3, theta)
        run = heavy_top.simulate(self.wheel, omega3, theta, rate, 10.0)
        self.assertLess(np.ptp(run.theta), 1e-6)
        self.assertAlmostEqual(heavy_top.mean_precession_rate(run) / rate, 1.0, delta=1e-4)
        simple = heavy_top.simple_precession_rate(self.wheel, omega3)
        self.assertAlmostEqual(rate / simple, 1.0, delta=0.02)

    def test_precession_rate_independent_of_inclination(self):
        omega3 = 120.0
        rates = []
        for deg in (30, 60, 90):
            theta = np.radians(deg)
            run = heavy_top.simulate(
                self.wheel,
                omega3,
                theta,
                heavy_top.slow_precession_rate(self.wheel, omega3, theta),
                8.0,
            )
            rates.append(heavy_top.mean_precession_rate(run))
        self.assertLess(np.ptp(rates) / np.mean(rates), 0.01)

    def test_energy_is_conserved_with_nutation(self):
        run = heavy_top.simulate(self.wheel, 40.0, np.radians(90), 0.0, 6.0, dt=1 / 480)
        energy = run.energy()[2:-2]
        self.assertLess(np.ptp(energy) / abs(energy.mean()), 2e-4)
        self.assertGreater(np.ptp(run.theta), 1e-3)

    def test_resting_wheel_falls_to_the_bottom(self):
        run = heavy_top.simulate(self.wheel, 0.0, np.radians(90), 0.0, 0.6)
        self.assertGreater(run.theta[-1], np.radians(120))

    def test_torque_perpendicular_to_angular_momentum_geometry(self):
        axis = np.array([1.0, 0.0, 0.0])
        gravity = np.array([0.0, 0.0, -1.0])
        torque = np.cross(0.2 * axis, 3.0 * 9.81 * gravity)
        self.assertAlmostEqual(float(torque @ axis), 0.0)
        np.testing.assert_allclose(torque, [0.0, 5.886, 0.0], atol=1e-9)

    def test_euler_matrix_is_rotation(self):
        r = heavy_top.euler_matrix(0.7, 1.1, -0.4)
        np.testing.assert_allclose(r @ r.T, np.eye(3), atol=1e-12)
        self.assertAlmostEqual(np.linalg.det(r), 1.0)


class ConstrainedGyroTests(unittest.TestCase):
    gyro = constrained_gyro.Gyro(i_s=1.0, i_t=0.5, spin=200.0, platform=1.0, gamma=np.radians(50))

    def test_equilibria(self):
        self.assertAlmostEqual(self.gyro.accel(0.0, 0.0), 0.0)
        self.assertAlmostEqual(self.gyro.accel(np.pi, 0.0), 0.0, places=12)

    def test_jacobi_integral_conserved_without_damping(self):
        run = constrained_gyro.simulate(self.gyro, np.pi - 0.4, 30.0, dt=1 / 1000)
        j = self.gyro.jacobi_integral(run.phi, run.phid)
        self.assertLess(np.ptp(j) / abs(j).max(), 1e-8)

    def test_small_oscillation_frequency(self):
        run = constrained_gyro.simulate(self.gyro, np.pi - 0.01, 3.0, dt=1 / 2000)
        dev = run.phi - np.pi
        crossings = np.where(np.diff(np.sign(dev)) != 0)[0]
        half = np.diff(run.t[crossings]).mean()
        self.assertAlmostEqual(
            np.pi / half / self.gyro.small_oscillation_frequency(), 1.0, delta=2e-3
        )

    def test_damped_gyro_settles_parallel_to_platform_axis(self):
        damped = constrained_gyro.Gyro(1.0, 0.5, 200.0, 1.0, np.radians(50), damping=3.0)
        run = constrained_gyro.simulate(damped, 0.6, 60.0)
        self.assertAlmostEqual(np.cos(run.phi[-1]), -1.0, places=3)
        axis = damped.figure_axis_in_platform(run.phi[-1])
        self.assertGreater(axis[2], 0.0)

    def test_equilibrium_axis_swivel_axis_and_c_are_coplanar(self):
        axis = self.gyro.figure_axis_in_platform(np.pi)
        b = self.gyro.swivel_axis_in_platform()
        triple = np.linalg.det(np.array([axis, b, [0.0, 0.0, 1.0]]))
        self.assertAlmostEqual(triple, 0.0, places=12)
        self.assertAlmostEqual(float(axis @ b), 0.0, places=12)

    def test_unstable_without_spin(self):
        slow = constrained_gyro.Gyro(1.0, 0.5, 0.0, 1.0, np.radians(50))
        self.assertTrue(np.isnan(slow.small_oscillation_frequency()))


class EarthTests(unittest.TestCase):
    def test_solar_and_lunar_precession_match_williams(self):
        sun = earth.to_arcsec_per_year(earth.mean_precession_rate(earth.GM_SUN, earth.AU))
        moon = earth.to_arcsec_per_year(
            earth.mean_precession_rate(earth.GM_MOON, earth.MOON_DISTANCE)
        )
        self.assertAlmostEqual(sun, 15.9489, delta=0.1)
        self.assertAlmostEqual(moon / sun, 34.457698 / 15.948870, delta=0.05)
        total = sun + moon
        self.assertAlmostEqual(
            earth.period_years(total / earth.YEAR * earth.ARCSEC), 25800, delta=400
        )

    def test_torque_vanishes_at_equinox_and_is_maximal_at_solstice(self):
        lon = np.radians([0, 90, 180, 270])
        torque = earth.torque_over_year(lon)
        self.assertAlmostEqual(torque[0], 0.0, places=12)
        self.assertAlmostEqual(torque[2], 0.0, places=12)
        self.assertAlmostEqual(torque[1], np.sin(2 * earth.OBLIQUITY), places=12)
        self.assertAlmostEqual(torque[3], np.sin(2 * earth.OBLIQUITY), places=12)

    def test_torque_is_zero_for_a_sphere(self):
        s = np.array([1.0, 0.0, 0.0])
        n = np.array([np.sin(0.4), 0.0, np.cos(0.4)])
        zero = earth.bulge_torque(s, n, earth.GM_SUN, earth.AU, ellipticity=0.0)
        np.testing.assert_allclose(zero, 0.0)

    def test_torque_tilts_axis_toward_ecliptic_and_is_perpendicular_to_axis(self):
        s = np.array([1.0, 0.0, 0.0])
        n = np.array([np.sin(0.4), 0.0, np.cos(0.4)])
        torque = earth.bulge_torque(s, n, 1.0, 1.0)
        self.assertAlmostEqual(float(torque @ n), 0.0, places=12)
        self.assertLess(torque[1], 0.0)

    def test_precession_is_retrograde_and_matches_mean_rate(self):
        years = 20
        times, axes = earth.integrate_axis(earth.GM_SUN, earth.AU, years, steps_per_year=800)
        azimuth = earth.azimuth_change(axes)
        measured = azimuth[-1] / (times[-1] / earth.YEAR)
        mean = earth.mean_precession_rate(earth.GM_SUN, earth.AU) * earth.YEAR
        self.assertLess(measured, 0.0)
        self.assertAlmostEqual(abs(measured) / mean, 1.0, delta=0.01)
        tilt = np.degrees(np.arccos(axes[:, 2]))
        self.assertLess(np.ptp(tilt), 0.01)

    def test_spatial_angle_after_100_years_matches_script(self):
        delta = np.radians(360 * 100 / 25850)
        self.assertAlmostEqual(np.degrees(delta), 1.39, places=2)
        self.assertAlmostEqual(np.degrees(earth.angle_between_axes(delta)), 0.55, places=2)


class ElasticityTests(unittest.TestCase):
    def test_steel_wire_from_script(self):
        area = np.pi * 1e-3**2 / 4
        dl = elasticity.elongation(100.0, 2.0, area, 210e9)
        self.assertAlmostEqual(dl * 1e3, 1.21, places=2)
        eps = dl / 2.0
        self.assertAlmostEqual(0.3 * eps * 1e-3 * 1e9, 181.9, places=1)

    def test_relations_for_steel(self):
        self.assertAlmostEqual(elasticity.shear_modulus(210e9, 0.3) / 1e9, 80.77, places=2)
        self.assertAlmostEqual(elasticity.bulk_modulus(210e9, 0.3) / 1e9, 175.0, places=6)
        self.assertAlmostEqual(elasticity.compressibility(210e9, 0.3), 5.714e-12, delta=1e-15)

    def test_compressibility_is_inverse_of_bulk_modulus(self):
        for mu in (-0.5, 0.0, 0.25, 0.45):
            k = elasticity.bulk_modulus(100.0, mu)
            self.assertAlmostEqual(elasticity.compressibility(100.0, mu) * k, 1.0)

    def test_volume_change_rubber_example(self):
        self.assertAlmostEqual(elasticity.volume_change_exact(0.02, 0.45), 1.7226e-3, places=7)
        self.assertAlmostEqual(elasticity.volume_change_linear(0.02, 0.45), 2.0e-3)

    def test_poisson_sign(self):
        self.assertGreater(elasticity.poisson_ratio(-1e-4, 3e-4), 0.0)

    def test_schematic_curve_is_linear_then_bends_and_continuous(self):
        eps = np.linspace(0, 2.0, 4001)
        sigma = elasticity.schematic_curve(eps)
        slope = np.gradient(sigma, eps)
        self.assertAlmostEqual(slope[100], 1.0, places=6)
        self.assertTrue(np.all(np.diff(sigma) >= -1e-12))
        self.assertLess(slope[-10], 0.5)
        self.assertLess(np.abs(np.diff(sigma)).max(), 2e-3)


if __name__ == "__main__":
    unittest.main()
