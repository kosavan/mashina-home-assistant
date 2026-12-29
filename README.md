# MASHINA for Home Assistant

[Русский](README.ru.md) · [MASHINA server](https://github.com/kosavan/mashina) · [Report a problem](https://github.com/kosavan/mashina-home-assistant/issues)

See how many kilometres remain until your next service and when you last filled up. Each vehicle shared by the owner appears as one device with six sensors.

| Sensor | Value |
|---|---|
| Odometer | Confirmed distance in km |
| Next service | Name of the next task |
| Service distance | Kilometres left |
| Service days | Days left |
| Overdue | Number of overdue tasks |
| Last fill | Date of the last fuel entry |

The integration reads your own MASHINA server every five minutes. Missing values stay unknown. A negative distance or day count indicates a passed limit. The component never writes to the vehicle log. The setup flow and sensor names support English, Russian, German, French, Spanish, Arabic, Hindi and Simplified Chinese.

## Install

> **Use HTTP only on a trusted local network.** With `http://`, Home Assistant sends the read-only key in plain text with every request. Use `https://` whenever possible.

1. Run [MASHINA](https://github.com/kosavan/mashina/releases/tag/v1.22.1) on a server that Home Assistant can reach. Enable `MASHINA_API_ENABLED=1`, restart MASHINA and create a read-only key for the vehicles you want to share. See [machine access](https://github.com/kosavan/mashina/blob/v1.22.1/docs/machine-access.md).
2. On Home Assistant 2025.4 or newer, search for **MASHINA** in [HACS](https://my.home-assistant.io/redirect/hacs_repository/?owner=kosavan&repository=mashina-home-assistant&category=integration) or open it in [Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=kosavan&repository=mashina-home-assistant&category=integration). Once the HACS catalog refreshes, you can install MASHINA without adding a custom repository. Download MASHINA and restart Home Assistant. For manual file installation, copy only [custom_components/mashina](custom_components/mashina) to the same path under your Home Assistant configuration directory.
3. Open **Settings → Devices & services → Add integration → MASHINA**. Enter the server URL without `/api` and the read-only key. For a private certificate authority, put only its trusted public PEM certificate in the Home Assistant configuration directory as `mashina-ca.crt` before setup. Renew expired keys through reauthentication.
4. Check the devices and values. Replace the example entity IDs in [the dashboard card](mashina-card.yaml) with those shown in your instance. If the vehicle has no recorded fill, the last fill date will be unknown.

## Upgrading from kosavan/mashina

The original server repository and this distribution use the same domain and directory. **Use one source at a time.** If the existing installation works, it can stay in place until you choose to switch.

1. Make a full Home Assistant backup, including the configuration directory. Keep an offline copy and note the current entity IDs and version. Keep the MASHINA entry under Devices & services, its read key and any private CA certificate.
2. If HACS manages the old download, remove that download and its old custom repository from HACS. Do not delete the configured MASHINA entry from Devices & services. For a manual installation, move the old component directory outside `custom_components`. Avoid restarting during the switch.
3. Download this integration into the same path. Restart Home Assistant and check the existing devices, entity IDs and dashboard after a refresh. The domain, config-entry format and unique IDs have not changed. If setup fails, restore the previous component version before restarting, or recover the complete Home Assistant backup. Do not reset the MASHINA server or its database.

## Source and verification

This repository publishes the Home Assistant component separately from the MASHINA server. The first package, **1.22.2**, uses the [component from MASHINA 1.22.1](https://github.com/kosavan/mashina/tree/c8f6960a041fc62aefeca6d83eb2304c4641c765/custom_components/mashina), its translations and [brand artwork](https://github.com/kosavan/mashina/blob/v1.22.1/design/identity/exports/mashina-symbol-app-icon.svg). It adds local brand files and distribution metadata. It does not update the server. Thanks to [lejacobdev](https://github.com/kosavan/mashina/pull/62) for the German setup translation.

[Automated checks](https://github.com/kosavan/mashina-home-assistant/actions/workflows/validate.yml) run HACS, hassfest and a Home Assistant Core test with temporary vehicles and a local test endpoint. Report issues without keys, personal vehicle details or backups.

[MIT license](LICENSE) · MASHINA contributors
