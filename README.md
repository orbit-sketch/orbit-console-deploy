# orbit-console-deploy

Build harness for the Orbit app (source: the private `Magostays/orbit-console`). Public so that macOS runners
are free; it holds no source and no keys. Same pattern as the other `orbit-sketch/*-deploy` repos.

The app is an Expo (React Native) app. No EAS and no Expo services: `expo prebuild`, CocoaPods and Xcode (iOS) and
Gradle (Android) build it here, and Orbit itself serves its over-the-air updates.

| Workflow | Builds | Goes to |
|---|---|---|
| `Build web` (`build-web.yml`) | `expo export --platform web` | Orbit, served at https://orbit.magostays.com/app/ |
| `Publish update` (`publish-update.yml`) | `expo export --platform ios --platform android`: the JavaScript bundles and assets | Orbit, offered to installed apps of the same runtime version |
| `Build iOS` (`build-ios.yml`) | Release archive, signed for the App Store (also runs on Apple-silicon Macs as an iPad app) | TestFlight |
| `Build Android` (`build-android.yml`) | Release APK and App Bundle, signed with the Orbit upload key, opened on an emulator first | R2 `app-builds/orbit-console/android/` (dl portal) and Google Play internal testing |

Orbit starts them from the source repo's push webhook: the web build and the update on every push to `main`, the
iOS and Android builds too when a pushed commit says `[ship]` (`[ship ios]` or `[ship android]` builds one). By hand (`workflow_dispatch`, inputs `ref`, `upload`,
`correlation`; iOS also `runner`):

    gh workflow run build-ios.yml -R orbit-sketch/orbit-console-deploy -f ref=main

How a run stays private: the source is cloned with a read-only deploy key into `src/`, every step runs through the
`silent` shell so the public log shows only exit codes, the full log is encrypted to `SILENT_LOG_RECIPIENT` and
kept as an artifact for 7 days (`silent-log` on inf reads it), builds go to App Store Connect or Orbit and are never
kept as artifacts, and the caches hold only public downloads (npm's). Secrets: `SECRETS.md`.

Updates. The app's `updates.url` is Orbit's `/api/v2/app/updates/manifest` (Expo Updates protocol). An installed app
checks on launch, downloads a newer bundle for its runtime version and offers a restart; JavaScript-only changes
never need TestFlight. A change to native code needs a new app version (the runtime version follows it) and a
`[ship]` build; Orbit also announces each TestFlight build and the app offers it. Web pages hear about a new web
build over Orbit's event stream and offer a reload. The iOS job runs on `macos-26-intel` by default (React Native
needs no Apple-silicon host, and those runners are often unavailable on the free tier).

Build numbers are `yyDDDHHMM` in IST, so each build is newer than the last on both platforms.
