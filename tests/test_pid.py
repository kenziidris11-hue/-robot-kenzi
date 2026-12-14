import unittest
from pid_controller.pid import PID


class TestPID(unittest.TestCase):

    def test_pid_output(self):
        controller = PID(1.0, 0.1, 0.05)

        output = controller.compute(
            setpoint=100,
            measurement=80,
            dt=1.0
        )

        self.assertEqual(output, 23.0)

    def test_output_limit(self):
        controller = PID(10.0, 0.0, 0.0)

        output = controller.compute(
            setpoint=100,
            measurement=0,
            dt=1.0
        )

        self.assertEqual(output, 100)

    def test_invalid_dt(self):
        controller = PID(1.0, 0.1, 0.05)

        with self.assertRaises(ValueError):
            controller.compute(100, 80, 0)


if __name__ == "__main__":
    unittest.main()
