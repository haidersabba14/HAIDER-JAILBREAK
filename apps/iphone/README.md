# HAIDER JAILBREAK iPhone Edition

SwiftUI companion app prototype for iOS 16+.

## Current implementation
- Dark black/blue dashboard.
- Manual PS4 local IP entry.
- Read-only connection check against `http://PS4-IP:8787/api/v1/status`.
- Displays model and firmware only when returned by a compatible bridge.
- Clearly marks GoldHEN status as unavailable until a trusted bridge supplies it.

## Bridge response contract
```json
{
  "model": "PS4 Fat",
  "firmware": "11.00"
}
```

The bridge is not implemented yet. Until it exists and is installed on a console, connection, file transfer, jailbreak monitoring, and tool management are not functional. The app does not exploit the console or change system settings.

## Build
Install XcodeGen, then run:
```sh
cd apps/iphone
xcodegen generate
xcodebuild -project HaiderJailbreak.xcodeproj -scheme HaiderJailbreak -sdk iphoneos -configuration Release -archivePath build/HaiderJailbreak.xcarchive archive CODE_SIGNING_ALLOWED=NO
```

An installable IPA must be signed with a valid Apple development certificate and provisioning profile. An unsigned archive is not installable as-is.
