NTrain 0.1.6 refreshes calendars when events end and removes finished events before network work.

- Each source checks again at its next event end, while keeping the regular 15-minute daytime / 30-minute overnight checks.
- Finished events disappear from the combined agenda before Wi-Fi or HTTPS requests can delay the redraw. Cached events expire even offline, and all-day events clear at local midnight.
- Failed requests keep their normal backoff; retained calendar data cannot trigger repeated immediate requests. Train polling remains at least 61 seconds apart and retained train numbers stay on screen.
- USB diagnostics include each calendar’s last successful update, next attempt and failure count. Existing settings and both calendar caches are preserved.

Requires Node.js 22+ and desktop Chrome or Edge. E1002 is not supported. Firmware installation replaces the display's existing firmware and preserves the NTrain settings partition.

```sh
npx --yes --package=https://github.com/guiseiz/ntrain/releases/download/v0.1.6/ntrain-setup-0.1.6.tgz ntrain-setup
```

You can also download the `.tgz`, verify it against SHA256SUMS, and follow [INSTALL.md](https://github.com/guiseiz/ntrain/blob/main/INSTALL.md).

**Preview status:** the event-end update has not yet been tested on a physical display. Browser Wi-Fi credential testing, saving a complete new configuration and the final disconnected acceptance check remain pending. See [the validation record](https://github.com/guiseiz/ntrain/blob/main/docs/INSTALLER_VALIDATION.md).
