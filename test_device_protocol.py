import unittest
from device_protocol import DeviceSession

class ProtocolTests(unittest.TestCase):
    def test_pair_and_revoke(self):
        s = DeviceSession()
        self.assertFalse(s.authorize("invalid"))
        token = s.pair(s.pairing_code())
        self.assertTrue(s.validate({"version": 1, "command": "wake"}, token))
        self.assertFalse(s.validate({"version": 1, "command": "unknown"}, token))
        self.assertIsNone(s.pair(s.pairing_code()))
        s.revoke()
        self.assertFalse(s.authorize(token))

    def test_attempt_limit(self):
        s = DeviceSession()
        for _ in range(5):
            self.assertIsNone(s.pair("invalid"))
        self.assertIsNone(s.pair(s.pairing_code()))

if __name__ == "__main__":
    unittest.main()
