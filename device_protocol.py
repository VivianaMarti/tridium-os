"""Transport-independent device protocol for TRIDIUM prototypes."""
import secrets
import hmac
import time

VERSION = 1
COMMANDS = frozenset(("hello", "status", "sleep", "wake", "greet"))
class DeviceSession:
    def __init__(self):
        self.device_id = secrets.token_hex(8)
        self._token = secrets.token_urlsafe(32)
        self._pair_code = str(secrets.randbelow(1000000)).zfill(6)
        self._expires = time.monotonic() + 120
        self._attempts = 0
        self._paired = False

    def renew_pairing(self):
        """Trusted local operator only; never exposed as a remote command."""
        if self._paired:
            raise PermissionError("Revoke existing session first")
        self._pair_code = str(secrets.randbelow(1000000)).zfill(6)
        self._token = secrets.token_urlsafe(32)
        self._expires = time.monotonic() + 120
        self._attempts = 0
        return self._pair_code

    def pairing_code(self):
        return self._pair_code

    def pair(self, code):
        if self._paired or self._attempts >= 5 or time.monotonic() >= self._expires:
            return None
        self._attempts += 1
        if not isinstance(code, str) or not hmac.compare_digest(code.encode('utf-8'), self._pair_code.encode('ascii')):
            return None
        self._paired = True
        return self._token

    def authorize(self, token):
        return self._paired and isinstance(token, str) and hmac.compare_digest(token.encode('utf-8'), self._token.encode('ascii'))

    def validate(self, message, token):
        return (self.authorize(token) and isinstance(message, dict)
                and type(message.get("version")) is int
                and message.get("version") == VERSION
                and isinstance(message.get("command"), str)
                and message["command"] in COMMANDS)

    def revoke(self):
        self._paired = False
        self._expires = 0
