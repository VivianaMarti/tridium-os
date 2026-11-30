import unittest
from device_state import DeviceController

class EnduranceTest(unittest.TestCase):
    def test_repeated_commands(self):
        device = DeviceController()
        token = device.pair(device.session.pairing_code())
        self.assertTrue(token)
        for i in range(1000):
            for command, sleeping in [('sleep', True), ('wake', False)]:
                state = device.command({'version': 1, 'command': command}, token)
                self.assertEqual(state['sleeping'], sleeping)
                self.assertFalse(state['motion_allowed'])
    def test_battery_and_sensor_cycles(self):
        device = DeviceController()
        for battery in range(100, -1, -1):
            device.update_battery(battery)
            self.assertEqual(device.telemetry()['battery'], battery)
            self.assertTrue(device.sensor_event('proximity_cm', 10)['obstacle'])
            self.assertFalse(device.sensor_event('proximity_cm', 50)['obstacle'])
            self.assertFalse(device.telemetry()['motion_allowed'])
        self.assertTrue(device.telemetry()['sleeping'])
    def test_renewal(self):
        device = DeviceController()
        token = device.pair(device.session.pairing_code())
        with self.assertRaises(PermissionError):
            device.session.renew_pairing()
        device.session.revoke()
        code = device.session.renew_pairing()
        new_token = device.pair(code)
        self.assertTrue(new_token)
        self.assertFalse(device.session.authorize(token))
        self.assertTrue(device.session.authorize(new_token))
