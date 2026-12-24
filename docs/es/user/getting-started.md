# Primeros pasos

## Instalación
Instala BTDoor Security+ mediante HACS como repositorio personalizado o copia `custom_components/btdoor_security_plus` en la configuración de Home Assistant. Reinicia y abre **Ajustes → Dispositivos y servicios → Añadir integración**.

## Configuración
Usa la cuenta MyHomeWeb autorizada por el propietario y empleada por la aplicación Door Entry oficial. Selecciona el gateway correcto y completa el aprovisionamiento SIP. No copies identidades, certificados ni credenciales de otra instalación.

### Campos de configuración

| Campo | Qué introducir |
|---|---|
| **Correo MyHomeWeb** | La dirección de correo con la que accedes a la aplicación Door Entry oficial. |
| **Contraseña MyHomeWeb** | La contraseña de la misma cuenta. Home Assistant la guarda para renovar el certificado SIP. |
| **Nombre de dispositivo registrado (DeviceName)** | El nombre con el que Home Assistant se registra en la nube BTicino. Mantén `HomeAssistant-BTicino-DoorEntry` o elige un nombre reconocible. |
| **Servidor SIP** | El servidor SIP de BTicino. Mantén `sipserver.bs.iotleg.com`, salvo que BTicino lo cambie. |
| **Verificar certificado del servidor SIP** | Desactivada de forma predeterminada. Si está activada, Home Assistant comprueba que el servidor pertenece realmente a BTicino, con la cadena de certificados recibida durante la configuración. Si la conexión falla después de activarla, vuelve a desactivarla desde *Reconfigurar*. |
| **Gateway** | Aparece solo si la cuenta tiene más de un gateway. Elige el de la instalación que quieres conectar. |

Puedes cambiar estos valores más tarde con *Reconfigurar*; el gateway sigue siendo el mismo. Si BTicino rechaza las credenciales guardadas, Home Assistant vuelve a pedir el correo y la contraseña.

## Opciones
Abre **Ajustes → Dispositivos y servicios → BTDoor Security+** y selecciona el icono de configuración. Ocultar un módulo quita su dispositivo y sus entidades; las llamadas y la apertura de la puerta siguen funcionando.

| Opción | Predeterminada | Efecto |
|---|---|---|
| **Mostrar Estado de la nube** | Activada | Conexión con la nube, sincronización del gateway y autenticación. |
| **Mostrar Monitor SIP** | Activada | Registro SIP, estado de la línea y comunicación. |
| **Mostrar Gestor de llamadas** | Activada | Estado, historial y estadísticas de llamadas, última llamada. |
| **Mostrar Monitor multimedia** | Activada | Estado de la sesión multimedia, códecs e información RTP/SRTP. |
| **Activar comando de voz rápido para la puerta** | Desactivada | Crea un interruptor para Alexa y Google Assistant que abre la puerta **sin código**. Cualquiera que pueda controlar un dispositivo autorizado puede abrirla; por eso, al activarla se pide una confirmación. |
| **Activar modo desarrollador** | Desactivada | Añade herramientas de diagnóstico: monitor de eventos, inspector de runtime, autodiagnósticos e informes de soporte. |
| **Mostrar Diagnóstico avanzado** | Desactivada | Muestra el dispositivo Diagnóstico avanzado. Requiere el modo desarrollador. |
| **Modo de depuración de soporte** | *Desactivado* | *Soporte* y *Depuración profunda* registran más detalles. Úsalos solo mientras reproduces un problema y después descarga los diagnósticos de la integración. |

## Primera verificación
Comprueba que el gateway y los dispositivos lógicos aparezcan una sola vez. Revisa Cloud y SIP y pulsa `button.apri_cancello` únicamente cuando sea seguro accionar la puerta física. La configuración, recarga y reinicio nunca deben abrirla automáticamente. Los Support Bundles siguen siendo privados.
