# HAIDER JAILBREAK iPhone Edition

SwiftUI companion app prototype for iOS 16+.

## Current implementation
- Dark black/blue dashboard.
- Manual Bridge host entry.
- Read-only request to `GET /api/v1/status`.
- Parses the Bridge service state separately from the console connection state.
- Displays model and firmware only when a connected Bridge explicitly returns a device object.
- Keeps unknown device fields explicit; no GoldHEN integration or status is part of this project.
- Shows an explicit warning that the current Bridge build is loopback-only and cannot be reached from another device over Wi-Fi.

## Important network limitation

The current Bridge implementation binds to localhost only for security. An iPhone cannot connect to a localhost service running on a separate PS4 or computer. Do not change the Bridge bind address to `0.0.0.0` as a workaround. A future LAN-capable version requires an authenticated pairing design, authorization, request protections, and security review first.

Also, the current Bridge is a local API scaffold and does not run on or communicate with a PS4. The iPhone dashboard is therefore a UI/API prototype, not a working console manager.

## Status response contract

The current Bridge returns a status document similar to:

```json
{
  "bridge": "HAIDER PS4 Bridge",
  "version": "0.1.2",
  "state": "service_ready",
  "connection_state": "not_connected",
  "device": null,
  "capabilities": {
    "health": true,
    "read_only_status": true,
    "file_transfer": false,
    "tool_management": false,
    "exploit_execution": false
  }
}
```

The app must not interpret a successful HTTP response as proof that the PS4 is connected. GoldHEN and third-party HEN integrations are outside the HAIDER project's scope.

## Build

Install XcodeGen, then run:

```sh
cd apps/iphone
xcodegen generate
xcodebuild -project HaiderJailbreak.xcodeproj -scheme HaiderJailbreak -sdk iphoneos -configuration Release -archivePath build/HaiderJailbreak.xcarchive archive CODE_SIGNING_ALLOWED=NO
```

CI produces an **unsigned preview IPA** and a sibling `.sha256` checksum file. The workflow checks ZIP integrity and confirms the app bundle contains an Info.plist before upload. An installable IPA must be signed with a valid Apple development certificate and provisioning profile. The unsigned artifact is not installable as-is. CI success validates packaging only, not jailbreak functionality.
