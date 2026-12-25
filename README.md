# Snow Globe

Ad-free virtual snow globe service on Andrew's NUC, tailnet-only at
https://nucwol3-ssd.taile72a68.ts.net:8505/ (internal 127.0.0.1:8139).
Andrew's idea (Dec 24, 2026): a persistent service in the Service Launcher —
a snow globe that prompts for permission to shake the phone, virtual snow
in a nice shape. Originally you could only shake again once the snow died
down; Andrew changed his mind the same evening (see v1.1.0).

- **Glass globe scene**: cabin with lit windows, pine trees, a snowman, moon
  and twinkling stars over a snowfield mound, wooden base with a brass plaque
- **Shake permission up front**: an "Enable shake" card explains the iOS
  Motion & Orientation prompt before it appears (CellRadar lesson,
  Dec 24, 2026); denied/unsupported gets a plain How-to-fix note and the
  tap-the-globe / Shake-button fallback still works
- **Unlimited shaking, amount only (v1.2.0, Andrew Dec 24, 2026)**: no
  one-shot lockout — shake as much as you want to really stir it up.
  Direction awareness from v1.1.0 was removed because it made flakes cling
  to the glass sides; only shake amount matters. Intensity accumulates as
  storm energy (calm → flurries → snowstorm → blizzard → whiteout): harder
  and repeated shaking launches a bigger share of settled flakes, boosts
  airborne ones upward, and keeps them aloft longer — more shake, more snow,
  again and again. The "% settled" bar stays truthful; the Shake
  button/tap fallback also stirs repeatedly
- Flake physics: per-flake terminal velocity, gentle flutter, anti-cling
  pull back from the glass sides, and landed flakes fade into the snowfield
  and disappear at the bottom like a real 3D globe (no visible pile of
  dots); a few flakes stay put each shake
- Vibrate tick on shake and on settling, screen wake lock while snow falls,
  reduced-motion gets a gentler flake count, PWA manifest + favicon
- Always-available OpenRC service (supervise-daemon), no start/stop controls;
  Service Launcher card (Fun) + MyApps Mac launcher, top padding clears the
  Awake/X overlay

## Changelog
- v1.2.0 (2026-12-24): removed direction-aware shaking (flakes clung to the sides); shake amount only, more shake = more snow repeatedly; landed flakes disappear into the snowfield.
- v1.1.0 (2026-12-24): removed settle lockout; unlimited intensity/direction-aware shaking.
- v1.0.0 (2026-12-24): initial service, launcher + MyApps cards, portfolio entry.
