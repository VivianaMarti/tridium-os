[Setup]
AppName=TRIDIUM OS Alpha
AppVersion=0.29
DefaultDirName={localappdata}\TRIDIUM-OS
DefaultGroupName=TRIDIUM OS
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=TRIDIUM-OS-Setup-0.29-alpha
Compression=lzma
SolidCompression=yes
WizardStyle=modern
SetupIconFile=tridy.ico
Uninstallable=yes

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Files]
Source: "tridy.ico"; DestDir: "{app}"
Source: "..\server.py"; DestDir: "{app}"
Source: "..\device_state.py"; DestDir: "{app}"
Source: "..\device_protocol.py"; DestDir: "{app}"
Source: "..\launch_tridy.py"; DestDir: "{app}"
Source: "..\Iniciar-TRIDY.bat"; DestDir: "{app}"
Source: "..\simulator\index.html"; DestDir: "{app}\simulator"
Source: "..\ALPHA_VALIDATION.md"; DestDir: "{app}"

Source: "..\MANUAL_USUARIO.md"; DestDir: "{app}"

Source: "..\ARQUITECTURA.md"; DestDir: "{app}"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"

[Icons]
Name: "{group}\TRIDY"; Filename: "{app}\Iniciar-TRIDY.bat"; WorkingDir: "{app}"; IconFilename: "{app}\tridy.ico"
Name: "{userdesktop}\TRIDY"; Filename: "{app}\Iniciar-TRIDY.bat"; WorkingDir: "{app}"; IconFilename: "{app}\tridy.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\Iniciar-TRIDY.bat"; Description: "Iniciar TRIDY"; Flags: postinstall shellexec skipifsilent unchecked
