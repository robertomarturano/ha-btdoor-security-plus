# Getting started

## Installation
Install BTDoor Security+ through HACS as a custom repository or copy `custom_components/btdoor_security_plus` into your Home Assistant configuration. Restart Home Assistant, then open **Settings → Devices & services → Add integration** and select BTDoor Security+.

## Configuration
Use the same owner-authorized MyHomeWeb account used by the official Door Entry application. Select the intended gateway and complete SIP provisioning. Do not copy identities, certificates or credentials from another installation.

### Setup fields

| Field | What to enter |
|---|---|
| **MyHomeWeb email** | The email address you use to sign in to the official Door Entry app. |
| **MyHomeWeb password** | The password of the same account. Home Assistant stores it to renew the SIP certificate. |
| **Registered device name (DeviceName)** | The name with which Home Assistant is registered in the BTicino cloud. Keep the suggested `HomeAssistant-BTicino-DoorEntry` or choose a name you will recognize. |
| **SIP server** | The BTicino SIP server. Keep the suggested `sipserver.bs.iotleg.com` unless BTicino changes it. |
| **Verify SIP server certificate** | Off by default. When on, Home Assistant checks that the server really belongs to BTicino, using the certificate chain received during setup. If the connection fails after you turn it on, use *Reconfigure* to turn it off again. |
| **Gateway** | Shown only when the account has more than one gateway. Choose the one of the plant to connect. |

You can change these values later with *Reconfigure*; the gateway stays the same. If BTicino rejects the saved credentials, Home Assistant asks for the email and password again.

## Options
Open **Settings → Devices & services → BTDoor Security+** and select the configuration icon. Hiding a module removes its device and entities; calls and gate opening keep working.

| Option | Default | Effect |
|---|---|---|
| **Show Cloud Status** | On | Cloud connection, gateway synchronization and authentication. |
| **Show SIP Monitor** | On | SIP registration, line status and communication. |
| **Show Call Manager** | On | Call state, history, statistics and last call. |
| **Show Multimedia Monitor** | On | Media session state, codecs and RTP/SRTP information. |
| **Enable quick voice command for assistants** | Off | Creates a switch for Alexa and Google Assistant that opens the gate **without a code**. Anyone who can command an authorized device can open it, so you must confirm when you turn it on. |
| **Enable Developer mode** | Off | Adds troubleshooting tools: event monitor, runtime inspector, self-tests and support reports. |
| **Show Advanced Diagnostics** | Off | Shows the advanced diagnostics device. Requires Developer mode. |
| **Support Debug mode** | *Disabled* | *Support* or *Deep debug* record more details. Use them only while reproducing a problem, then download the integration diagnostics. |

## First verification
Confirm that the gateway and logical devices appear only once. Check Cloud and SIP entities, then press `button.apri_cancello` only when it is safe to operate the physical gate. Setup, reload and restart must never open the gate automatically.

Enable Developer Mode or Support Debug only while troubleshooting. Support Bundles are sanitized but should still be treated as private.
