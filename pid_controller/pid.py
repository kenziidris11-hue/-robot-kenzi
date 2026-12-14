class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0
        self.previous_error = 0

    def compute(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measurement

        self.integral += error * dt
        derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        output = max(-100, min(100, output))

        self.previous_error = error
        return output


if __name__ == "__main__":
    controller = PID(1.0, 0.1, 0.05)

    output = controller.compute(
        setpoint=100,
        measurement=80,
        dt=1.0
    )

    print("PID Controller Test")
    print("-------------------")
    print("Setpoint:", 100)
    print("Measurement:", 80)
    print("PID Output:", output)
