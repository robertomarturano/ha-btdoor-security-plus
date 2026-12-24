# Solución de problemas

## Mensajes durante la configuración

| Mensaje | Qué hacer |
|---|---|
| No se puede conectar con MyHomeWeb. | Comprueba que Home Assistant tiene acceso a Internet y vuelve a intentarlo. |
| Correo electrónico o contraseña de MyHomeWeb incorrectos. Comprueba las credenciales usadas en la aplicación BTicino Door Entry. | Inicia sesión en la aplicación oficial Door Entry con el mismo correo y la misma contraseña, y vuelve a introducirlos. |
| La nube BTicino devolvió una respuesta inesperada. | Espera unos minutos y vuelve a intentarlo. Si continúa, consulta el registro. |
| No se encontró ningún gateway Door Entry compatible. | Comprueba en la aplicación Door Entry que esta cuenta ve el gateway. |
| No se puede conectar con el servidor SIP BTicino. | Comprueba la conexión a Internet. Si activaste la verificación del certificado del servidor SIP, desactívala en el formulario y vuelve a intentarlo. |
| Las credenciales o el certificado SIP aprovisionados fueron rechazados. | Repite la configuración desde el primer paso. |
| No se pudo aprovisionar o validar el dispositivo SIP BTicino. | Repite la configuración. Si continúa, consulta el registro. Comprueba que la cuenta ve el gateway configurado. Si la verificación del certificado del servidor SIP está activa, desactívala desde *Reconfigurar*. |
| Error inesperado. Revisa el registro de Home Assistant. | Abre **Ajustes → Sistema → Registros** y busca `btdoor_security_plus`. |
| Este gateway ya está configurado. | No hay que hacer nada: usa la entrada existente o elige otro gateway. |
| La cuenta seleccionada no contiene el gateway configurado. | Inicia sesión con la cuenta propietaria del gateway configurado. |

## Avisos en Home Assistant

| Mensaje | Qué hacer |
|---|---|
| Falta el certificado BTicino | Abre *Reconfigurar* y completa la configuración: el certificado se solicita de nuevo. |
| Es necesario reiniciar para las frases BTDoor Assist | Reinicia Home Assistant una vez: las frases nuevas se cargan al arrancar. |

## La puerta no se abre

1. Comprueba que la conexión SIP está registrada.
2. Mira la puerta antes de repetir la orden. Si la conexión se cortó después del envío, puede que ya se haya abierto: la integración no reenvía la orden por sí sola.
3. Con más de un gateway, elige cuál abrir.

## Informar de un problema

Abre **Ajustes → Dispositivos y servicios → BTDoor Security+** y elige **Descargar diagnósticos**. Los datos sensibles se eliminan, pero lee el archivo antes de compartirlo. No publiques nunca contraseñas, certificados ni claves.

## Eliminar la integración

1. Abre **Ajustes → Dispositivos y servicios → BTDoor Security+** y elige **Eliminar** en el menú de la entrada (se llama **Bticino DS+ Suite**). Home Assistant borra entonces de forma definitiva el estado guardado, los eventos, el **historial de llamadas**, los archivos exportados, los registros y los informes de soporte de esta integración. Con la última entrada borra también las frases de voz, salvo las que hayas modificado. Si quieres conservar el historial de llamadas, cópialo antes en otro lugar.
2. Quita BTDoor Security+ de HACS o elimina `custom_components/btdoor_security_plus`. **También se borran los certificados guardados en esa carpeta.**
3. Hasta la versión 1.1.0-rc.17 estos archivos permanecen en la carpeta de configuración. Elimínalos a mano si ya no los necesitas:
   - `custom_sentences/<idioma>/btdoor_security_plus.yaml` y `.sha256`: las frases de voz.
   - `.storage/btdoor_security_plus.*`: estado guardado, eventos e **historial de llamadas**.
   - `btdoor_security_plus/`: archivos exportados, si existe.
4. Reinicia Home Assistant.

La eliminación no contacta con BTicino: Home Assistant no borra el nombre de dispositivo registrado en su nube.
