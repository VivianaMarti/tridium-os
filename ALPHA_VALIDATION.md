# TRIDIUM OS — Alpha validation

Estado: candidato en desarrollo; no aprobado.

## Instalación local

1. Obtener el repositorio privado con acceso autorizado.
2. Instalar Python 3.11 y un navegador moderno.
3. Desde la raíz ejecutar `python -m unittest discover -v`.
4. Ejecutar `python server.py` y abrir http://localhost:8765/simulator/.
5. Para vincular el controlador, usar el código mostrado en la consola dentro de dos minutos. Si vence, reiniciar el servidor; la renovación desde la interfaz aún no está integrada.

## Lista de aceptación

- [ ] Pruebas Python y sintaxis JavaScript aprobadas.
- [ ] Inicio sin errores de consola.
- [ ] Voz y micrófono en español e inglés.
- [ ] Juegos, emociones, rutinas y modo silencioso.
- [ ] Persistencia y borrado de memoria tras recargar.
- [ ] Vinculación, autorización y rechazo de comandos inválidos.
- [ ] Sueño, despertar, batería, obstáculos y parada visual.
- [ ] Recuperación tras desconectar el servidor.
- [ ] Sesión de dos horas: registrar errores y uso de memoria/CPU al inicio y cada 30 minutos.
- [ ] Probar proveedores externos individualmente con claves propias en variables de entorno, nunca en el repositorio. OPENAI_API_KEY, ANTHROPIC_API_KEY, ANTHROPIC_MODEL, GEMINI_API_KEY, GEMINI_MODEL; OPENAI_MODEL opcional.

## Límites

Servidor local exclusivamente. Sensores y movimientos simulados. Estados del controlador y la interfaz parcialmente sincronizados. No hay aplicación móvil nativa ni hardware conectado. Las pruebas de voz, proveedores y duración requieren ejecución real. No declarar versión 1.0 Alpha aprobada hasta registrar los resultados.
