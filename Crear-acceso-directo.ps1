$ErrorActionPreference = 'Stop'
$launcher = Join-Path $PSScriptRoot 'Iniciar-TRIDY.bat'
if (-not (Test-Path -LiteralPath $launcher -PathType Leaf)) { throw 'No se encuentra Iniciar-TRIDY.bat' }
$desktop = [Environment]::GetFolderPath('DesktopDirectory')
$path = Join-Path $desktop 'TRIDY.lnk'
if (Test-Path -LiteralPath $path) { throw 'Ya existe un acceso directo TRIDY. No se sobrescribira.' }
$shell = New-Object -ComObject WScript.Shell
$link = $shell.CreateShortcut($path)
$link.TargetPath = $launcher
$link.WorkingDirectory = $PSScriptRoot
$link.Description = 'Iniciar TRIDIUM OS local'
$link.Save()
Write-Host 'Acceso directo creado.'
