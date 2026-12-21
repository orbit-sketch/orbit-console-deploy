# orbit-console-deploy

Build harness for the Orbit app (source: the private `Magostays/orbit-console`). Public so that macOS runners
are free; it holds no source and no keys. Same pattern as the other `orbit-sketch/*-deploy` repos.

| Workflow | Builds | Goes to |
|---|---|---|
| `Build iOS` (`build-ios.yml`) | Release archive, signed for the App Store | TestFlight (iOS) |
| `Build Mac` (`build-mac.yml`) | Compose Desktop `.pkg` for the Mac App Store, sandboxed | TestFlight for Mac |

Both are started by hand or by a tool (`workflow_dispatch`, inputs `ref`, `upload`, `correlation`):

    gh workflow run build-ios.yml -R orbit-sketch/orbit-console-deploy -f ref=main

How a run stays private: the source is cloned with a read-only deploy key into `src/`, every step runs through the
`silent` shell so the public log shows only exit codes, the full log is encrypted to `SILENT_LOG_RECIPIENT` and
kept as an artifact for 7 days (`silent-log` on inf reads it), builds are uploaded to App Store Connect and never
kept as artifacts, and the caches hold only public downloads. Secrets: `SECRETS.md`.

Build numbers are `yyDDDHHMM` in IST, so each build is newer than the last on both platforms.
