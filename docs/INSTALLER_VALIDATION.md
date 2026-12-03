# Installer validation

Checks recorded through December 3, 2026. This record distinguishes software, browser flashing and direct USB checks from complete first-time provisioning.

## Version 0.1.6 direct USB validation — December 3, 2026

- The connected display was still running 0.1.2. Both calendar caches had already refreshed after USB connection, before inspection. Checksummed superseded cache records retained an older multi-day gap, but no contemporaneous failure log was available to establish its cause. Raw logs, flash backups and event data remain private and excluded from the repository/package.
- Backed up the 20 KiB settings partition, then installed only the application region from the verified published 0.1.6 installer. Esptool verified the written data hash. Application: **1,343,216 bytes**, SHA-256 `706df869a7e9eb3ce5a89fa9ea7a7174143688d744affcfaaf64506842f49684`. No settings partition was written by the updater.
- Requested a calendar refresh without changing configuration. Both HTTPS feeds parsed and saved successfully; their independent compact caches contained 16 and 7 events and occupied 704 and 380 bytes. Two subsequent automatic timer wakes reported live mode, connected Wi-Fi, zero calendar failure counts, successful display refreshes, and both transit directions. The observed transit attempts were 61 seconds apart.
- A readback of the settings partition confirmed the saved configuration was byte-for-byte unchanged. A subsequent full restart reported firmware 0.1.6 and restored both caches with the same fresh timestamps and event counts.
- The battery measurement rose from 3.252 V on the initial observation to 3.523 V during USB operation. This is evidence of a low initial reading, not proof of the earlier calendar-stall cause or a calibrated capacity measurement. Battery-only operation and a real event-end transition have not yet been observed in this session.

## Version 0.1.6 calendar event-end refresh — November 30, 2026

- Each source now schedules its next successful-fetch follow-up at the earlier of the background interval and its next event end. Failure backoff and Retry-After remain independent, preventing expired cached events from causing repeated immediate requests.
- Finished cached events are removed before Wi-Fi/network work, with another expiry check after association/clock synchronization. The shared renderer keeps received train numbers and shows the next ongoing/upcoming events. The existing event-end wake deadline still applies offline and overnight. The current time is read again after a panel redraw before reserving the next 511 request, preserving the 61-second minimum.
- 160 native/Python tests and 18 installer tests pass. Added coverage includes per-source event deadlines, regular background checks, three-second panel allowance, failed event-end fetches, no repeat redraw/request loops, local-midnight all-day expiry, disabled/changed calendars, events ending during parsing, and multiple days offline. The ESP32-S3 firmware builds successfully.
- Both configured Google feeds returned HTTP 200 and parsed successfully during a private, read-only host diagnostic. No event titles, feed URLs or credentials were included in logs or package files. This does not establish the cause of the reported multi-day device stall.
- No USB serial device was available, so this update has not been installed or checked on the physical display. New calendar timing/failure diagnostics will help distinguish source failures from a stopped device when it is connected.
- Rebuilt the installer firmware, browser assets and source archive. The 29-file package allowlist and firmware-integrity checks pass. A separate rendered setup page shows version 0.1.6 and the updated event-end/background refresh guidance without browser errors; no credentials or device settings were entered or changed.
- [GitHub release validation](https://github.com/guiseiz/ntrain/actions/runs/46465943588) passed. The downloaded 0.1.6 package passed checksum, 29-file allowlist, all four firmware hashes, 153 source-file comparisons and private-credential exclusion; its CLI reports 0.1.6. Published application: **1,343,216 bytes**, SHA-256 `706df869a7e9eb3ce5a89fa9ea7a7174143688d744affcfaaf64506842f49684`. Installer archive SHA-256: `8ea3c34a71ed60b0bffc0f4a17f9a0e9452b88fa16004419261b1db6e0463c85`.

## Version 0.1.5 shared heading and arrival hierarchy — November 22, 2026

- Matched trains-only to Figma node 101:623: one shared route/stop header, one full-width rule, direction and next departure clock, a 194 px next-arrival number, and up to three 46 px later arrivals with clocks per side. Geist Mono remains Light (300) per the user's legibility preference; the existing battery percentage remains in the shared footer.
- Reused the local battery asset after verifying it renders pixel-identically to the Figma asset at its native 17 × 12 size. The calendar-layout previews remain byte-identical. Trains-only previews cover normal and wide values, mixed routes, two available predictions and unusually long waits with bounded fallback sizes.
- 145 native/Python tests and 18 installer tests pass. New checks cover four sorted/deduplicated arrivals per side, unchanged two-arrival calendar mode, partial/empty/failed updates retaining older predictions, migration of saved two-arrival caches, new-cache round trips, and rejection of invalid/truncated cache records without replacing existing history.
- The ESP32-S3 build passes. Browser assets, firmware, source and previews were rebuilt; the 29-file package allowlist, private-credential checks and firmware hashes pass. The rendered 0.1.5 setup page shows the shared-heading preview and updated help text without browser errors.
- [GitHub release validation](https://github.com/guiseiz/ntrain/actions/runs/45108427752) passed. The downloaded 0.1.5 package passed checksum, 29-file allowlist, all four firmware hashes, 151 source-file comparisons and private-credential checks; its CLI reports 0.1.5. Published application: **1,342,320 bytes**, SHA-256 `2935a35fd279079976856be35e51883bf380204ca2b97783c34cf3cee9d227d6`. Installer archive SHA-256: `b72201fac1aa6ba1b5f3ddded8933ba31462232cf2951a6d41c98214b55f493e`.
- Installer-only update: no user device was flashed or reconfigured. The existing hardware provisioning limitations below still apply; the release remains a preview.

## Version 0.1.4 battery percentage — November 22, 2026

- Both layouts show an estimated whole-number battery percentage beside an icon whose fill follows the charge. The conversion uses piecewise interpolation of Seeed's E-series voltage calibration points; `~` distinguishes the estimate from a measured fuel-gauge value. Missing/nonpositive readings show `?` rather than 0%.
- 137 native/Python tests and 18 installer tests pass. New coverage includes empty, full and intermediate charge, missing readings, bounds and monotonicity across the voltage range, matching icon fill, unclipped footer text and unchanged dashboard content in both layouts. The ESP32-S3 firmware builds successfully.
- Rebuilt both installer previews, browser assets, four firmware regions and source archive. The rendered 0.1.4 setup page loads the new battery percentage and has no browser errors. The 29-file package allowlist and credential/firmware checks pass.
- [GitHub release validation](https://github.com/guiseiz/ntrain/actions/runs/45107022133) passed. The downloaded 0.1.4 archive passed checksum, 29-file allowlist, firmware integrity, all 151 application/source-file comparisons and private-credential checks; its CLI reports 0.1.4. Published application: **1,253,744 bytes**, SHA-256 `0b3808eb21439d89cb273473f2c651957e4f48ca16ab86322000f2b896af8ada`. Installer archive SHA-256: `5cc0fb443513d1c1d0f258e71a44e53aba6633d7cfe4330f1d6b11732885e3ea`.
- At the user's request, only the installer was updated. No physical device was flashed or configured for this release; battery estimation has not been calibrated against a full discharge of this particular battery. The installer remains a preview.

## Version 0.1.3 trains-only layout — November 22, 2026

- Added an explicit, backward-compatible display layout setting. Missing settings retain the original calendar layout. Trains-only mode displays one direction in each equal-width half and skips calendar fetches, agenda merge and calendar-triggered wake-ups, including when a configuration retains calendar URLs.
- 133 native/Python tests and 18 installer tests pass. New checks cover legacy defaults, invalid modes, both disabled calendar sources, ignored persisted calendar caches, unchanged 61-second wake cadence, both direction panels at their original large numeral size, and retained predictions through stale/offline states.
- The firmware builds successfully. Both preview layouts are rendered by the shared firmware renderer. Browser checks verified layout switching, Left side / Right side labels, hidden/disabled calendar setup, restored calendar controls on switching back, an updated loaded preview, and no browser errors. These checks used a separate local form without saving settings to a device.
- Browser assets, four firmware regions and source were rebuilt. Package checks pass with the explicit 29-file allowlist (including the new trains-only preview), matching firmware hashes and private-credential exclusion.
- [GitHub release validation](https://github.com/guiseiz/ntrain/actions/runs/45100217810) passed. The downloaded 0.1.3 archive passed its checksum, 29-file allowlist, four firmware hashes, source integrity/correspondence and private-credential checks. The CLI reports 0.1.3. Published application: **1,253,152 bytes**, SHA-256 `7e1219bdbd3b39214ed17b978522da48fb0c13f59e85d99d3d5faa4ea175979a`. Installer archive SHA-256: `02867bffdca2692d5eb7543e42a33589c029db286a6802a55ce264db25ad2f92`.
- This mode has not been provisioned onto the user's physical display. Existing device credentials, transit selections and calendar configuration were not changed. The release remains a preview; the first-time provisioning acceptance items below still apply.

## Version 0.1.2 diagnostics — November 22, 2026

- The reported calendar stall had recovered before inspection. Both feeds had synced at approximately 5:57 PM Pacific on November 22. Saved configuration matched the November 19 backup; the compact calendar caches occupied 706 and 67 bytes and restored successfully after reset. No original failure history was available, so the reason for the preceding multi-day gap could not be established.
- The 0.1.1 baseline completed three consecutive successful live transit cycles at Unix times 1795399164, 1795399225 and 1795399286, exactly 61 seconds apart. Wi-Fi signal was -33 to -37 dBm. Both rows received two predictions; the agenda merged both sources without an incomplete-source flag.
- Identified a separate deterministic status bug: the ordinary-RAM `Snapshot` defaulted to demo mode after every deep-sleep wake, while the code cleared that flag only on cold boot. Live predictions could therefore be accompanied by “Waiting for Wi-Fi setup.” Version 0.1.2 makes live mode the default and explicitly marks generated demo data.
- 130 native/Python tests and 16 installer tests pass. A framebuffer regression test compares cold-boot and timer-wake rendering with retained live caches, and distinguishes both from the demo footer. Firmware and bundled installer/source assets were rebuilt; package checks passed.
- Local application image: **1,252,528 bytes**, SHA-256 `4e645199dedcee5f0559d3ab7a072da6e9e0065dcd5bb338b0a1a3d7d5fd5acd`. Credential-free serial diagnostics now include the clock, battery voltage, wake/reset causes and live-mode flag.
- Installed that image with esptool hash verification. Both calendar feeds fetched and saved successfully (706 and 67 bytes), then restored with the same event counts and fresh timestamps after a full restart. Two separately observed timer wakes reported `live=1`, connected Wi-Fi and successful transit updates; no setup-mode fallback or cache-storage errors occurred. The active saved configuration was identical before and after the update.
- Battery voltage was 3.480–3.512 V during USB diagnostics. That measurement alone does not establish why the earlier stall occurred. These checks were performed with USB attached; a fully disconnected power test and first-time browser provisioning remain separate acceptance items.
- [GitHub release validation](https://github.com/guiseiz/ntrain/actions/runs/45098042876) passed. The downloaded 0.1.2 archive passed checksum, allowlist, firmware integrity, source correspondence and private-credential checks; its CLI reports 0.1.2. The Linux-built application is **1,252,368 bytes**, SHA-256 `249241a0f50862f85822121cff45f056671588fad7de60f1b28aed165bdfc3d4`; hardware verification above used the local build of the same source. The release remains a preview.

## Version 0.1.1 — November 19, 2026

- 129 native/Python tests and 16 Node installer tests pass. New coverage checks completed events from both cached feeds, ongoing/all-day events, expiry during a panel refresh, intact retained train rows, compact-cache round trips, maximum-size caches and rejection of damaged cache data.
- Native framebuffer previews show the retained-arrival message only once, in the bottom footer. All train numbers, arrival clocks and row positions remain unchanged.
- The local firmware build is **1,252,352 bytes**, SHA-256 `c01a0ef8956a8b3f34d08d92cab09175fd232ad24ce32f6e8226e015e015b4ed`. It was flashed to the E1001 with all region hashes verified. USB disconnected after the successful upload; cache migration and restart verification were deferred until the November 22 checks recorded above.
- Rebuilt browser assets, bundled firmware and source archive. Package checks pass with the explicit 28-file allowlist and matching firmware hashes.
- [GitHub's release build](https://github.com/guiseiz/ntrain/actions/runs/44505690446) also passed. Downloaded the resulting archive, verified its checksum, all four firmware hashes, source archive integrity, correspondence with the changed source files and exclusion of private credentials. Its CLI reports 0.1.1. The published Linux-built application is **1,252,192 bytes**, SHA-256 `c2c21449102ede2e36a898947a082ecfcb24d49a4986751f3fcb08d65dcd5187`; the hardware upload above used the local build of the same source. The [0.1.1 release](https://github.com/guiseiz/ntrain/releases/tag/v0.1.1) remains a preview.

## Version 0.1.0 software checks

- 113 native/Python tests, including independent route, stop and direction matching; identical row selections; backward-compatible configuration; calendar merge/recurrence; scheduling and retained arrivals.
- 16 Node installer tests: configuration and calendar URL validation, packaged firmware integrity, sparse flash regions that exclude NVS, mocked USB acknowledgements/failures, local-server origin protections and calendar response limits.
- ESP32-S3 firmware build with the pinned PlatformIO configuration. Application image: 1,250,576 bytes; SHA-256 `c72aff268108d889044caed246d05f0ae08f88cf4bd95ee1f8e433665db5cde1`.
- Rendered setup page: independent N Judah / 38 Geary selections, direction and stop dropdowns, stop search, rejected non-Google calendar URL, and optional empty calendars.
- Package allowlist and credential checks. The package includes the browser bundle, four firmware regions, catalog, source and notices; no private configuration, backup flash images or diagnostic logs.
- Downloadable `.tgz` launched with offline `npm exec` from an empty directory, without a project dependency install. Metadata and the browser setup page loaded successfully; both route controls rendered with no console errors.
- Desktop Chrome opened the local installer and its native Web Serial chooser on November 16. The chooser correctly reported no compatible device while the E1001 was disconnected; cancellation returned to the setup page.

The Python run reports three existing certificate-parsing deprecation warnings. GitHub Actions independently rebuilds and tests the firmware and installer on Linux; see [build results](https://github.com/guiseiz/ntrain/actions/workflows/ci.yml). The first Linux run exposed missing byte-swap header declarations in the native libical configuration, which are now enabled specifically for Linux builds.

## Published firmware verified over USB — November 19, 2026

- Connected a physical E1001 and flashed the four firmware regions from the published `ntrain-setup-0.1.0.tgz` using Python esptool. All written regions passed esptool's hash verification. This tests the released binary, not the browser flasher.
- Published application image: **1,250,416 bytes**, SHA-256 `5b4255363c090d09b2b753ada9083d4146c789090b4885525d8178dd76ad1cf9`. The earlier local build above and the Linux release build have different binary hashes; this is the image actually installed in this check.
- Backed up the NVS settings partition before flashing and read it again afterward. The active saved configuration was identical, including Wi-Fi, transit choices and both calendar subscriptions. Runtime cache/deadline writes changed other NVS bytes. Backups and raw logs remain private and are excluded from git and the package.
- The installed firmware reported version `0.1.0` and the `transit-rows-v1` capability, restored both calendar caches, and connected to saved Wi-Fi.
- Requested a calendar refresh over USB without saving configuration. Both HTTPS feeds parsed successfully: 16 and 6 upcoming events, with 16 merged events and `incomplete=0`. Firmware reported a completed display refresh, 9,388 bytes of free stack, and 1,788 seconds of deep sleep. This was during the configured quiet hours; live transit polling and the subsequent autonomous wake were not observed in this session.

## Browser firmware installation verified — November 19, 2026

After Chrome became available, the physical E1001 was selected in its Web Serial chooser. The published 0.1.0 installer completed firmware flashing to 100%, automatically reconnected, and displayed `NTrain 0.1.0 connected`. Its Wi-Fi scan returned nearby networks. The form remained empty and was not saved. After releasing the browser's USB connection, another NVS read confirmed that the active configuration still matched the original backup exactly. Firmware reconnected to saved Wi-Fi, rendered and entered deep sleep.

The restart check also exposed `NOT_ENOUGH_SPACE` errors in the earlier calendar-save logs: a successful fetch updated RAM, but the full raw calendar blobs could not replace their older copies in NVS. Version 0.1.1 addresses this with bounded compact cache storage while retaining compatibility with existing caches.

## First-time provisioning check still required

Browser Wi-Fi credential testing and saving the complete form have not been exercised on a fresh physical installation. The existing user's configuration was preserved rather than replaced with test choices. Before marking the release stable, complete those steps, verify live arrivals and calendars, then verify an autonomous wake with the computer disconnected. These remaining checks keep the release in preview status.

The existing dashboard firmware and hardware have a separate [validation history](VALIDATION.md). That history does not substitute for testing this installer end to end.
