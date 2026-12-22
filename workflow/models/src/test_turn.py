import pathlib
import random
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import turn


class TurnTest(unittest.TestCase):
    def test_skill_ends(self):
        self.assertAlmostEqual(turn.mouse_accel(0), 2)
        self.assertAlmostEqual(turn.mouse_accel(100), 10)
        self.assertAlmostEqual(turn.stop_turn_speed(100), 540)

    def test_first_think_and_frame_by_hand(self):
        # 90 degrees at gain 10: 900 + 5400; friction removes the 5400, so 900 * 0.02 = 18 degrees/s.
        accel = turn.think(90, 0, 0, 10)
        self.assertAlmostEqual(accel, 6300)
        yaw, speed, released = turn.turn(0, 0, accel, 540, 0.02)
        self.assertAlmostEqual(speed, 18)
        self.assertAlmostEqual(yaw, 0.36)
        self.assertFalse(released)

    def test_damping_reverses_the_order_before_arrival(self):
        # 20 degrees short at 300 degrees/s: 20 - 30 = -10, so the order is to brake.
        self.assertAlmostEqual(turn.think(20, 0, 300, 10), -5500)
        # Brake and friction together remove (5500 + 5400) * 0.02 = 218 degrees/s in one frame.
        self.assertAlmostEqual(turn.turn(0, 300, -5500, 540, 0.02)[1], 82)

    def test_friction_does_not_reverse(self):
        self.assertEqual(turn.turn(0, 50, 0, 540, 0.02)[1], 0)
        self.assertEqual(turn.turn(0, -50, 0, 540, 0.02)[1], 0)

    def test_cap_limits_the_view_not_the_mouse(self):
        yaw, speed, released = turn.turn(0, 700, 5400, 540, 0.01)
        self.assertAlmostEqual(yaw, 5.4)
        self.assertAlmostEqual(speed, 700)
        self.assertTrue(released)

    def test_rounding(self):
        self.assertEqual(turn.rint(2.5), 3)
        self.assertEqual(turn.rint(-2.5), -3)
        self.assertEqual(turn.shown(0.70), 0)
        self.assertEqual(turn.shown(0.71), 1.40625)

    def test_wrap(self):
        self.assertEqual(turn.wrap(190), -170)
        self.assertEqual(turn.wrap(-190), 170)

    def test_left_and_right_agree(self):
        a, _ = turn.trial(100, 90, 0.02, 2, random.Random(1))
        b, _ = turn.trial(100, -90, 0.02, 2, random.Random(1))
        self.assertEqual([t for t, _ in a], [t for t, _ in b])
        for (_, x), (_, y) in zip(a, b):
            self.assertAlmostEqual(x, -y)

    def test_measures(self):
        path = [(1, 20), (2, 4), (3, -12), (4, 3)]
        self.assertEqual(turn.first_within(path, 10), 2)
        self.assertEqual(turn.stays_within(path, 10), 4)
        self.assertEqual(turn.overshoot(path), 12)
        self.assertIsNone(turn.stays_within(path[:3], 10))


if __name__ == '__main__':
    unittest.main()
