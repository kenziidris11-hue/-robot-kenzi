# Robot Kenzi

Repository ini merupakan proyek robotika untuk memenuhi tugas praktikum Week 8.

## Project Structure

- `hardware/` : Dokumentasi perangkat keras robot.
- `firmware/` : Program firmware robot.
- `ros2_ws/` : Workspace ROS 2.
- `pid_controller/` : Program PID Controller menggunakan Python.
- `tests/` : Pengujian program PID.
- `docs/` : Dokumentasi proyek.

## PID Controller

Program PID digunakan untuk menghitung keluaran kontrol berdasarkan nilai setpoint dan measurement.

## Testing

Jalankan pengujian menggunakan perintah:

```bash
python3 -m unittest discover -s tests -v
```

## Author

Muhammad Kenzi Idris
