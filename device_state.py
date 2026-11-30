"""Local hardware abstraction; no physical actuators are connected."""
from threading import RLock
from device_protocol import DeviceSession

class DeviceController:
    def __init__(self):
        self.session = DeviceSession()
        self.lock = RLock()
        self.battery = 100
        self.sleeping = False
        self.last_event = None

    def pair(self, code):
        with self.lock:
            return self.session.pair(code)

    def telemetry(self):
        return {"device_id": self.session.device_id, "battery": self.battery,
                "sleeping": self.sleeping, "last_event": self.last_event,
                "hardware": "simulated"}

    def command(self, message, token):
        with self.lock:
            if not self.session.validate(message, token):
                raise PermissionError("Unauthorized or invalid command")
            cmd = message["command"]
            if cmd == "sleep":
                self.sleeping = True
            elif cmd == "wake":
                if self.battery <= 5:
                    raise ValueError("Low battery")
                self.sleeping = False
            elif cmd == "greet" and not self.sleeping:
                self.last_event = "greet"
            return self.telemetry()

    def update_battery(self, value):
        with self.lock:
            if type(value) is not int or not 0 <= value <= 100:
                raise ValueError("Invalid battery")
            self.battery = value
            if value <= 5:
                self.sleeping = True
