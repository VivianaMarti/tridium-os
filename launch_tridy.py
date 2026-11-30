"""Local desktop launcher."""
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8765"

def ready():
    try:
        with urllib.request.urlopen(BASE + "/api/status", timeout=1) as response:
            return response.status == 200
    except OSError:
        return False

def main():
    if ready():
        webbrowser.open(BASE + "/simulator/")
        return
    process = subprocess.Popen([sys.executable, str(ROOT / "server.py")], cwd=ROOT)
    try:
        for _ in range(40):
            if process.poll() is not None:
                raise RuntimeError("El servidor terminó antes de iniciar.")
            if ready():
                webbrowser.open(BASE + "/simulator/")
                print("TRIDY iniciado. Presioná Ctrl+C para cerrar el servidor.")
                process.wait()
                return
            time.sleep(0.25)
        raise RuntimeError("El servidor no respondió.")
    except KeyboardInterrupt:
        pass
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()

if __name__ == "__main__":
    main()
