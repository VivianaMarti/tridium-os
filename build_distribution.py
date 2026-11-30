"""Build a source-only Windows alpha distribution."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
FILES = (
    "server.py", "device_state.py", "device_protocol.py",
    "launch_tridy.py", "Iniciar-TRIDY.bat", "Crear-acceso-directo.ps1",
    "simulator/index.html", "ALPHA_VALIDATION.md", "MANUAL_USUARIO.md", "ARQUITECTURA.md",
)

def main():
    for name in FILES:
        if not (ROOT / name).is_file():
            raise FileNotFoundError(name)
    output = ROOT / "dist" / "TRIDIUM-OS-0.29-alpha.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for name in FILES:
            archive.write(ROOT / name, "TRIDIUM-OS/" + name)
    with ZipFile(output) as archive:
        if archive.testzip() is not None:
            raise RuntimeError("Archivo ZIP corrupto")
    print(output)

if __name__ == "__main__":
    main()
