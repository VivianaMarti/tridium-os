import json
import threading
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
import server
from device_state import DeviceController

class IntegrationTest(unittest.TestCase):
    def setUp(self):
        server.controller = DeviceController()
        self.http = ThreadingHTTPServer(('127.0.0.1', 0), server.Handler)
        self.thread = threading.Thread(target=self.http.serve_forever, daemon=True)
        self.thread.start()
        self.base = 'http://127.0.0.1:' + str(self.http.server_port)
    def tearDown(self):
        self.http.shutdown()
        self.http.server_close()
        self.thread.join()
    def post(self, path, body, token=''):
        req = Request(self.base + '/api/device/' + path, data=json.dumps(body).encode(), headers={'Content-Type':'application/json','Authorization':'Bearer '+token})
        with urlopen(req, timeout=3) as response:
            return json.load(response)
    def test_pair_sleep_wake(self):
        token = self.post('pair', {'code':server.controller.session.pairing_code()})['token']
        for cmd, expected in [('sleep',True),('wake',False)]:
            self.assertEqual(self.post('command',{'version':1,'command':cmd},token)['sleeping'],expected)
    def test_unauthorized(self):
        with self.assertRaises(HTTPError) as error:
            self.post('command',{'version':1,'command':'sleep'})
        self.assertEqual(error.exception.code,403)
    def test_low_battery(self):
        token = self.post('pair', {'code':server.controller.session.pairing_code()})['token']
        server.controller.update_battery(3)
        with self.assertRaises(HTTPError) as error:
            self.post('command',{'version':1,'command':'wake'},token)
        self.assertEqual(error.exception.code,400)

if __name__ == '__main__':
    unittest.main()
