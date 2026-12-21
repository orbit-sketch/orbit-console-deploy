# Secrets and variables

Set these under **Settings → Secrets and variables → Actions**. Secrets are encrypted, never printed in logs and
not given to workflows started from forks, which is what makes a public build repo safe. Variables are plain text
and public; only non-sensitive values go there.

## Variables

| Name | Value |
|---|---|
| `SOURCE_REPO` | `Magostays/orbit-console` |
| `ORBIT_URL` | `https://orbit.magostays.com` |
| `SILENT_LOG_RECIPIENT` | the age public key the private build logs are encrypted to (read them on inf with `silent-log`) |

## Secrets

| Name | What it is |
|---|---|
| `SOURCE_REPO_SSH_KEY` | private half of the read-only deploy key on `Magostays/orbit-console` |
| `IOS_DIST_CERT_P12_BASE64`, `IOS_DIST_CERT_PASSWORD` | the team's iOS Distribution certificate (Q3NS779DWG), the one the Mago apps use |
| `IOS_PROVISIONING_PROFILE_BASE64` | App Store profile "Orbit iOS App Store" for `com.magostays.orbit` |
| `MAC_*` (five, below) | unused since the app moved to Expo: the iOS build runs on Macs; kept for a native Mac build |
| `MAC_APP_CERT_P12_BASE64` | Mac App Distribution certificate T26G56R883 ("3rd Party Mac Developer Application") |
| `MAC_INSTALLER_CERT_P12_BASE64` | Mac Installer Distribution certificate LAPG75XCHR ("3rd Party Mac Developer Installer") |
| `MAC_CERT_PASSWORD` | password of both Mac `.p12` files |
| `MAC_PROVISIONING_PROFILE_BASE64` | Mac App Store profile "Orbit Mac App Store" for `com.magostays.orbit` |
| `MAC_RUNTIME_PROVISIONING_PROFILE_BASE64` | Mac App Store profile for the bundled JVM, App ID `com.oracle.java.com.magostays.orbit` |
| `ORBIT_RELEASE_TOKEN` | Orbit's release token (`/root/.config/orbit/app-release-token` on slack-orbit; `orbit_app.py token` makes a new one) |
| `ORBIT_UPDATE_KEY` | the header the app sends with update checks (orbit.json `app.update_key` on slack-orbit); read by app.config.ts at prebuild and export |
| `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8_BASE64` | App Store Connect API key "Orbit TestFlight" (App Manager), for the upload |

The originals are on inf in `/root/.appstoreconnect/signing/orbit-20261221/` and `/root/.ios-signing/mago-app/`
(mode 600). Profiles expire with their certificates (iOS May 2027, Mac Dec 2027).
