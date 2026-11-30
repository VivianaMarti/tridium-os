# TRIDY — Manual de usuario
TRIDIUM OS 0.29 · Candidato Alpha

## Instalación en Windows
Instalá Python 3.11 desde https://www.python.org/downloads/ si todavía no lo tenés. Cuando el instalador Alpha esté disponible y validado, ejecutalo desde el repositorio privado autorizado. También podés extraer el paquete ZIP completo y ejecutar Iniciar-TRIDY.bat. No ejecutes copias de origen desconocido.

El lanzador abre el navegador en http://127.0.0.1:8765/simulator/. Mantené abierta la consola. Para cerrar el servidor iniciado por el lanzador, presioná Ctrl+C en esa consola.

## Primer encuentro
Seleccioná idioma, voz y personalidad. Podés escribir o usar el micrófono si el navegador lo admite y otorgás permiso. Probá «Hola», «Estoy triste», «Estoy feliz» o «Juguemos». El juego de números acepta respuestas del uno al diez y «Cancelar».

## Memoria y preferencias
Probá «Me llamo Ana» o «Recordá que me gusta el café». Los recuerdos se guardan localmente en el navegador. Usá los controles de borrado para eliminarlos. El aprendizaje adaptativo es opcional. La configuración centralizada permite ajustar sonidos, idioma, personalidad, voz y rutinas. Las rutinas requieren que el simulador permanezca abierto. Los archivos de preferencias no incluyen recuerdos ni credenciales.

## Motores de inteligencia artificial
El modo local funciona sin configurar proveedores externos. GPT, Claude y Gemini requieren configurar sus respectivas claves mediante variables de entorno antes de iniciar el servidor. Consultá ALPHA_VALIDATION.md para los nombres de variables. No pegues claves en conversaciones ni en el repositorio. Los proveedores pueden cobrar por uso. Compartir recuerdos con un proveedor es opcional. Si falla la conexión, TRIDY vuelve al modo local; seleccioná nuevamente el proveedor para reintentar.

## TRIDIUM Connect
Consultá batería y estado simulado, sueño y despertar. Para vincular el controlador local, utilizá el código temporal que aparece en la consola del servidor. Si vence, reiniciá el servidor. La cámara es una vista local opcional; la detección de presencia depende del navegador y no identifica personas.

## Diagnóstico
Abrí Autodiagnóstico TRIDIUM y seleccioná Comprobar sistema. El registro técnico conserva hasta 50 eventos durante la sesión. Podés exportar un informe JSON sin conversaciones ni credenciales.

## Solución de problemas
- Si no abre el navegador, visitá la dirección local indicada arriba.
- Si falta Python, instalalo y volvé a iniciar el lanzador.
- Si el micrófono no funciona, verificá permisos o utilizá el teclado.
- Si falla una IA externa, comprobá la configuración y el estado del servidor.
- Si el sistema no responde, cerrá el servidor y volvé a iniciarlo.

## Límites de la versión
Es un simulador Alpha en desarrollo, no un robot físico. No incluye aplicación móvil nativa ni control real de motores. La batería y los sensores son simulados. La voz, los proveedores externos, el instalador y las sesiones prolongadas requieren validación real. No es un dispositivo de asistencia médica ni de emergencia.
