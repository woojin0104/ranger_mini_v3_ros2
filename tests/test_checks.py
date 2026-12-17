"""No hardware or ROS installation is required."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_can import assess
from wheel_test import ready


class Status(unittest.TestCase):
    def setUp(self):
        self.s = {0x211: [bytes.fromhex('00 01 01 E0 00 00 00 00')] * 4,
                  0x221: [bytes(8)] * 4, 0x291: [bytes(3)] * 4}

    def test_ok(self):
        self.assertTrue(assess(self.s, True)[0])
        self.assertIn("48.0 V", assess(self.s)[1])

    def test_reject_incomplete(self):
        for k in self.s:
            self.assertFalse(assess({**self.s, k: []})[0])

    def test_reject_each_error_byte_and_estop(self):
        for i in (0, 4, 5, 6, 7):
            data = bytearray(self.s[0x211][0])
            data[i] = 1
            self.assertFalse(assess({**self.s, 0x211: [data]*3})[0])

    def test_rc_and_standby(self):
        for mode in (0, 3):
            self.s[0x211] = [bytes([0, mode, 1, 224, 0, 0, 0, 0])] * 3
            self.assertTrue(assess(self.s)[0])
            self.assertFalse(assess(self.s, True)[0])

    def test_voltage(self):
        self.s[0x211] = [bytes(8)] * 4
        self.assertFalse(assess(self.s)[0])

    def test_motion(self):
        for k, data in [(0x221, b'\x00\x01'+bytes(6)), (0x291, b'\x03\x00'), (0x291, b'\x00\x01')]:
            self.assertFalse(assess({**self.s, k: [data]*4}, True)[0])

    def test_ros_state(self):
        s = SimpleNamespace(vehicle_state=0, control_mode=1, error_code=0, battery_voltage=48, motion_mode=0)
        self.assertTrue(ready(s))
        s.control_mode = 3
        self.assertFalse(ready(s))


if __name__ == '__main__':
    unittest.main()
