# TRIDIUM OS — Arquitectura técnica
Candidato Alpha 0.29

## Componentes
- simulator/index.html: interfaz web, comportamiento local, memoria del navegador, juegos, voz mediante APIs del navegador, configuración y diagnóstico.
- server.py: servidor HTTP local, interfaz de proveedores de IA y controlador.
- device_protocol.py: sesiones, vinculación temporal y autorización.
- device_state.py: estado y sensores simulados; no controla motores físicos.
- launch_tridy.py: inicio del servidor y apertura del navegador.
- installer/TRIDIUM.iss: definición del instalador Windows.
- build_distribution.py: distribución ZIP mediante lista explícita de archivos.

## Flujo
Usuario → simulador → reglas locales o API de chat → proveedor configurado.
TRIDIUM Connect → API de dispositivo → sesión autorizada → controlador simulado.

## Interfaces
GET /api/status: disponibilidad de configuración de proveedores.
POST /api/chat: conversación con proveedor seleccionado.
POST /api/device/pair: vinculación local.
POST /api/device/command: comandos autorizados del controlador.

## Seguridad y privacidad
El servidor está destinado al equipo local. No exponerlo directamente a Internet. Las claves de proveedores se configuran mediante variables de entorno. La memoria local solo se comparte con proveedores si se habilita esa opción. Los informes técnicos excluyen conversaciones y credenciales. La vinculación local no equivale a seguridad de producción para dispositivos remotos.

## Validación y distribución
GitHub Actions ejecuta pruebas Python, comprobación de sintaxis JavaScript, pruebas Chromium y generación de paquetes. Consultar los resultados de cada ejecución antes de distribuir. El instalador requiere Python y no cuenta inicialmente con firma digital.

## Evolución hacia hardware
Definir una interfaz de transporte independiente, telemetría real, autenticación de dispositivos, límites físicos y parada de emergencia independiente del navegador. Validar sensores, alimentación y actuadores en banco antes de permitir movimiento. Estas funciones son objetivos futuros, no capacidades actuales.

## Límites
No existe todavía robot físico integrado, aplicación móvil nativa ni sincronización completa de estados. Las pruebas reales de voz, IA externa, Windows y duración deben registrarse en ALPHA_VALIDATION.md antes de aprobar la versión.
