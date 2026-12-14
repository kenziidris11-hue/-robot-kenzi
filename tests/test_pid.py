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


if __name__ == "__main__":
    unittest.main()
