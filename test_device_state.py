import unittest
from device_state import DeviceController

class DeviceTests(unittest.TestCase):
    def test_sensors(self):
        d = DeviceController()
        self.assertTrue(d.sensor_event("proximity_cm", 10)["obstacle"])
        self.assertFalse(d.sensor_event("proximity_cm", 50)["obstacle"])
        self.assertTrue(d.sensor_event("lift", True)["lifted"])
        self.assertFalse(d.telemetry()["motion_allowed"])
        with self.assertRaises(ValueError):
            d.sensor_event("proximity_cm", -1)

    def test_low_battery(self):
        d = DeviceController()
        token = d.pair(d.session.pairing_code())
        d.update_battery(5)
        self.assertTrue(d.telemetry()["sleeping"])
        with self.assertRaises(ValueError):
            d.command({"version": 1, "command": "wake"}, token)

if __name__ == "__main__":
    unittest.main()
