# Troubleshooting

## Messages during setup

| Message | What to do |
|---|---|
| Unable to connect to MyHomeWeb. | Check that Home Assistant can reach the internet, then try again. |
| Incorrect MyHomeWeb email or password. Check the credentials used in the BTicino Door Entry app. | Sign in to the official Door Entry app with the same e-mail and password, then enter them again. |
| The BTicino cloud returned an unexpected response. | Wait a few minutes and try again. If it persists, read the log. |
| No compatible Door Entry gateway was found. | Check in the Door Entry app that this account sees the gateway. |
| Unable to connect to the BTicino SIP server. | Check the internet connection. If you turned on the SIP server certificate check, turn it off in the form and try again. |
| The provisioned SIP credentials or certificate were rejected. | Repeat the setup from the first step. |
| Unable to provision or validate the BTicino SIP device. | Repeat the setup. If it persists, read the log. Check that the account sees the configured gateway. If the SIP server certificate check is on, turn it off from *Reconfigure*. |
| Unexpected error. Review the Home Assistant log. | Open **Settings → System → Logs** and look for `btdoor_security_plus`. |
| This gateway is already configured. | Nothing to do: use the existing entry, or choose another gateway. |
| The selected account does not contain the configured gateway. | Sign in with the account that owns the configured gateway. |

## Notices in Home Assistant

| Message | What to do |
|---|---|
| BTicino certificate missing | Open *Reconfigure* and complete the setup: the certificate is requested again. |
| Restart required for BTDoor Assist sentences | Restart Home Assistant once: the new sentences are loaded at startup. |

## The gate does not open

1. Check that the SIP connection is registered.
2. Look at the gate before you repeat the command. If the connection dropped after sending, the gate may already have opened: the integration does not send the command again by itself.
3. With more than one gateway, choose which one to open.

## Report a problem

Open **Settings → Devices & services → BTDoor Security+** and choose **Download diagnostics**. Sensitive data is removed, but read the file before sharing it. Never publish passwords, certificates or keys.

## Remove the integration

1. Open **Settings → Devices & services → BTDoor Security+**, then choose **Delete** from the menu of the entry (named **Bticino DS+ Suite**). Home Assistant then deletes the saved state, events, **call history**, exported files, logs and support reports of this integration, permanently. With the last entry it also deletes the voice sentences, except those you edited. To keep the call history, copy it elsewhere first.
2. Remove BTDoor Security+ from HACS, or delete `custom_components/btdoor_security_plus`. **Certificates stored in that folder are deleted too.**
3. Up to version 1.1.0-rc.17 these files stay in the configuration folder. Delete them by hand if you no longer need them:
   - `custom_sentences/<language>/btdoor_security_plus.yaml` and `.sha256`: the voice sentences.
   - `.storage/btdoor_security_plus.*`: saved state, events and the **call history**.
   - `btdoor_security_plus/`: exported files, if present.
4. Restart Home Assistant.

Removal does not contact BTicino: the device name registered in its cloud is not deleted by Home Assistant.
