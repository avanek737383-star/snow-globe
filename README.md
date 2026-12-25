# Snow Globe

Ad-free virtual snow globe service on Andrew's NUC, tailnet-only at
https://nucwol3-ssd.taile72a68.ts.net:8505/ (internal 127.0.0.1:8139).
Andrew's idea (Dec 24, 2026): a persistent service in the Service Launcher —
a snow globe that prompts for permission to shake the phone, virtual snow
in a nice shape, and you can only shake it again once the snow has died down.

- **Glass globe scene**: cabin with lit windows, pine trees, a snowman, moon
  and twinkling stars over a snowfield mound, wooden base with a brass plaque
- **Shake permission up front**: an "Enable shake" card explains the iOS
  Motion & Orientation prompt before it appears (CellRadar lesson,
  Dec 24, 2026); denied/unsupported gets a plain How-to-fix note and the
  tap-the-globe / Shake-button fallback still works
- **Settle lockout (the whole point)**: shaking launches ~680 flakes into a
  swirling storm; while any snow is still falling, further shakes are
  ignored with a "wait for it to settle" status, the Shake button is
  disabled, and a truthful "% settled" bar fills as flakes land. Only when
  the snow has died down (≥99.5% settled, with a 30s hard cap so it can
  never lock forever) does the globe re-arm for the next shake
- Flake physics: per-flake terminal velocity, flutter, decaying swirl,
  glass-boundary bounce, landing on the snowfield mound; a few flakes stay
  put each shake, like a real globe
- Vibrate tick on shake and on settling, screen wake lock while snow falls,
  reduced-motion gets a gentler flake count, PWA manifest + favicon
- Always-available OpenRC service (supervise-daemon), no start/stop controls;
  Service Launcher card (Fun) + MyApps Mac launcher, top padding clears the
  Awake/X overlay

## Changelog
- v1.0.0 (2026-12-24): initial service, launcher + MyApps cards, portfolio entry.
