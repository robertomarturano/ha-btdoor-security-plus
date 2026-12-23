# Compatibilidad

<!-- checkpoint-2026-10-30:start -->
## 2026-10-30

El 30 de octubre de 2026, el candidato instalado superó las comprobaciones sin acciones físicas en Home Assistant 2026.10.4 tras el reinicio del usuario. Se verificaron por SSH los 119 archivos y las huellas sin cambios de certificados y claves. Siguen pendientes el ciclo de vida, HACS y reversión, seguridad, pruebas físicas y experiencia de uso; estos resultados no certifican una copia local diferente.

[2026-10-30](../../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

BTDoor Security+ está dirigido a **Home Assistant Core desde la 2026.1.0 hasta la versión estable actual**. La línea actual, ahora 2026.12.x, es el entorno principal de validación final; la versión mínima solo se acepta tras superar los controles. Importar el código no demuestra compatibilidad runtime.

Compilación, pruebas automáticas, runtime Home Assistant, gateway físico, Alexa y Google Assistant son evidencias separadas. Instalación limpia, actualización, configuración, recarga, descarga, reinicio, identidad del registro y aislamiento multi-entry son obligatorios antes de Stable.

Alexa tiene validación real. Google Assistant se admite mediante la exposición de entidades Home Assistant, pero sigue sin verificar.
