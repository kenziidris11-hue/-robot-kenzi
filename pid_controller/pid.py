class PID:
    def __init__(self, kp, ki, kd, output_min=-100, output_max=100):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.output_min = output_min
        self.output_max = output_max

        self.integral = 0.0
        self.previous_error = 0.0

    def compute(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measurement

        derivative = (error - self.previous_error) / dt

        # Menghitung integral sementara
        new_integral = self.integral + error * dt

        # Menghitung output sementara
        raw_output = (
            self.kp * error
            + self.ki * new_integral
            + self.kd * derivative
        )

        # Anti-Windup: integral tidak ditambah jika output
        # sudah melewati batas dan error mendorong lebih jauh.
        if not (
            raw_output > self.output_max and error > 0
            or raw_output < self.output_min and error < 0
        ):
            self.integral = new_integral

        # Menghitung ulang output
        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        output = max(
            self.output_min,
            min(self.output_max, output)
        )

        self.previous_error = error

        return output


if __name__ == "__main__":
    controller = PID(
        kp=1.0,
        ki=0.1,
        kd=0.05
    )

    output = controller.compute(
        setpoint=100,
        measurement=80,
        dt=1.0
    )

    print("PID Controller with Anti-Windup")
    print("--------------------------------")
    print("Setpoint:", 100)
    print("Measurement:", 80)
    print("PID Output:", output)
