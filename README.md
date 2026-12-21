# orbit-console-deploy

Build harness for the Orbit app (source: the private `Magostays/orbit-console`). Public so that macOS runners
are free; it holds no source and no keys. Same pattern as the other `orbit-sketch/*-deploy` repos.

| Workflow | Builds | Goes to |
|---|---|---|
| `Build iOS` (`build-ios.yml`) | Release archive, signed for the App Store | TestFlight (iOS) |
| `Build Mac` (`build-mac.yml`) | Compose Desktop `.pkg` for the Mac App Store, sandboxed | TestFlight for Mac |
| `Build web` (`build-web.yml`) | Kotlin/Wasm bundle | Orbit, served at https://orbit.magostays.com/app/ |

Orbit starts them from the source repo's push webhook: the web build on every push to `main` (the web app updates
with no store step), the iOS and Mac builds too when a pushed commit says `[ship]`. By hand (`workflow_dispatch`,
inputs `ref`, `upload`, `correlation`):

    gh workflow run build-ios.yml -R orbit-sketch/orbit-console-deploy -f ref=main

How a run stays private: the source is cloned with a read-only deploy key into `src/`, every step runs through the
`silent` shell so the public log shows only exit codes, the full log is encrypted to `SILENT_LOG_RECIPIENT` and
kept as an artifact for 7 days (`silent-log` on inf reads it), builds are uploaded to App Store Connect and never
kept as artifacts, and the caches hold only public downloads. Secrets: `SECRETS.md`.

After an upload each workflow tells Orbit the build (`POST /api/v2/app/releases`, release token); open apps hear
about it at once and offer the update: a reload on the web, TestFlight on iPhone and Mac. Apple allows no code
download into an iOS app, so TestFlight (automatic updates on) is how native builds arrive. Mac jobs run on
`macos-26-intel`: Apple-silicon runners are often unavailable on the free tier.

Build numbers are `yyDDDHHMM` in IST, so each build is newer than the last on both platforms.
