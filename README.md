# Snow Globe

Ad-free virtual snow globe service on Andrew's NUC, tailnet-only at
https://nucwol3-ssd.taile72a68.ts.net:8505/ (internal 127.0.0.1:8139).
Andrew's idea (Dec 24, 2026): a persistent service in the Service Launcher —
a snow globe that prompts for permission to shake the phone, virtual snow
in a nice shape. Originally you could only shake again once the snow died
down; Andrew changed his mind the same evening (see v1.1.0).

- **Glass globe scene (v1.5.0, cleaned up v1.7.0, snow-ified v1.10.0)**:
  a real photo of the five Van Eks inside the globe (Andrew's pick,
  Dec 24, 2026, replacing the cabin drawing), snow-ified Christmas
  morning Dec 25, 2026 in two iterative passes with Andrew — string
  lights, warm golden glow, and settled snow on hair/shoulders, then
  snow turned up about 50% everywhere because the family woke up to an
  actual white Christmas — drawn exactly once, fit to the full width of the
  glass so all five stay visible, snow falls in front, snowfield mound
  at the bottom, wooden base with a "Van Ek Family" brass plaque. No
  blurred second copy behind it and no curved glass-highlight arc:
  Andrew flagged both on his phone the same evening (the blurred copy
  read as the picture being in there twice, duplicate heads/edges at
  the top and sides; the highlight read as a stray curved line).
  Photo is metadata-stripped
- **Shake permission up front (phone only)**: an "Enable shake" card
  explains the iOS Motion & Orientation prompt before it appears
  (CellRadar lesson, Dec 24, 2026); denied/unsupported gets a plain
  How-to-fix note and the tap-the-globe / Shake-button fallback still
  works. Since v1.11.1 the card only renders on an Apple touch device
  (touch + iOS/iPadOS UA/platform + motion-permission API) — no shake
  prompt on desktop (desktop Chrome exposes the permission API too,
  which leaked the card in v1.11.0), and it
  disappears once granted so the globe grows into the space
- **Natural-globe shaking (v1.4.0, Andrew Dec 24, 2026)**: not every
  flake goes up to the top, and flakes already falling are never boosted
  upward again — that looked unnatural. Each shake gently lifts a fresh
  batch of settled flakes to varied, mostly low heights and brings out
  brand-new flakes that come up from the bottom snowfield (v1.4.0; they
  used to reappear suspended near the top) and launch all the way to
  the top of the glass (v1.6.0 — launch speed solved from the drag
  model per flake, peaking just inside the top at its own x, varied a
  little so they don't crest in a flat sheet; the old gentle launch
  peaked halfway), so the snowflake count keeps
  increasing shake after shake toward a generous phone-safety ceiling
  (6,000, with settled flakes recycled as new top flakes once it is hit so the height never caps; HUD shows the live airborne count — as flakes settle they are
  subtracted from the total, since shaking is what adds more). Existing airborne flakes only feel a
  whisper of sideways turbulence and keep drifting down at their own
  terminal velocity. The enable-shake prompt is a compact centered card
  above the globe, so the button needs no scrolling to reach.
- **Unlimited shaking, amount only (v1.2.0)**: no one-shot lockout;
  direction awareness from v1.1.0 was removed because it made flakes cling
  to the glass sides; only shake amount matters. Storm label still climbs
  calm → flurries → snowstorm → blizzard → whiteout with intensity, and
  the "% settled" bar stays truthful
- Flake physics: per-flake terminal velocity, gentle flutter, anti-cling
  pull back from the glass sides, and landed flakes fade into the snowfield
  and disappear at the bottom like a real 3D globe (no visible pile of
  dots); a few flakes stay put each shake
- Vibrate tick on shake and on settling, screen wake lock while snow falls,
  reduced-motion gets a gentler flake count, PWA manifest + favicon
- Always-available OpenRC service (supervise-daemon), no start/stop controls;
  Service Launcher card (Fun) + MyApps Mac launcher. No in-app name
  header/tagline/footer (the window already names it); the globe scales
  to fill the window maximized or phone, HUD is a compact bottom bar,
  no scrollbar, auto light/dark follows the system scheme

## Changelog
- v1.11.1 (2026-12-27): shake-prompt desktop leak fixed. v1.11.0 gated
  the Enable-shake card on `DeviceMotionEvent.requestPermission` merely
  existing, but desktop Chrome exposes that API in secure contexts
  (verified headless Chrome 159), so the wave-1 re-capture still showed
  the card on desktop/maximized with "shake your phone" wording. The
  card now requires touch + iOS/iPadOS UA/platform (incl. iPadOS
  desktop-UA multi-touch) + the permission API; non-Apple devices just
  listen for motion with no prompt. Unit tests cover desktop
  Chrome/Safari, touchscreen Windows, iPhone, iPad, iPadOS, Android.
- v1.11.0 (2026-12-27): Aero app-ification — name header/tagline/footer removed, globe scales to fill the window (stage-sized canvas, ResizeObserver), HUD compact bottom bar, no unnecessary scrollbar, auto light/dark, shake prompt only where a motion-permission API exists (never desktop; Android needs no prompt), honest desktop settled wording. Shake physics/photo/HUD counts unchanged.
- v1.10.0 (2026-12-25): snow-ified family-photo background for Christmas
  morning. Iterative development with Andrew: plain family photo first,
  then string lights across the top, a warm golden candlelight glow, and
  settled snow on everyone's hair and shoulders, then snow increased
  about 50% everywhere (falling, settled, trees, and ground) because
  Dec 25, 2026 was an actual white Christmas. Andrew picked the final
  image ("that's epic") as the globe background before recording a
  Christmas post shaking it. Metadata-stripped JPEG, same framing.
- v1.9.0 (2026-12-24): fixed snow capping at 50% height after shaking a while (Andrew's screenshot at 3,129 flakes): the fireworks fan was splitting total speed so sideways flakes lost their climb, and at the 6,000-flake ceiling new top flakes stopped entirely, leaving only gentle settled lifts. Upward speed is now preserved exactly (sideways burst capped), and settled flakes recycle as new top flakes at the ceiling so every shake still sends snow to the top.
- v1.8.0 (2026-12-24): header clears the hub Awake/X pills (safe-area aware, compact centered title/subtitle); flakes burst out in random directions like fireworks instead of going straight up, then fall naturally when they hit an edge of the globe.
- v1.7.0 (2026-12-24): removed the curved inner glass-highlight arc and the blurred duplicate photo behind the family picture; the photo is drawn once, fit to the full width of the glass.
- v1.6.0 (2026-12-24): new flakes launch from the bottom all the way to the top of the glass instead of peaking halfway; launch speed solved from the drag model per flake.
- v1.5.0 (2026-12-24): Van Ek family photo of all five inside the globe instead of the cabin drawing, snow in front; settled flakes subtract from the snowflake total.
- v1.4.0 (2026-12-24): new flakes rise up from the bottom snowfield instead of reappearing near the top; enable-shake text box shrunk, centered, and moved above the globe so enabling needs no scroll.
- v1.3.0 (2026-12-24): natural-globe physics — existing flakes never boosted to the top, gentle varied lift, every shake spawns more flakes so the count keeps growing.
- v1.2.0 (2026-12-24): removed direction-aware shaking (flakes clung to the sides); shake amount only, more shake = more snow repeatedly; landed flakes disappear into the snowfield.
- v1.1.0 (2026-12-24): removed settle lockout; unlimited intensity/direction-aware shaking.
- v1.0.0 (2026-12-24): initial service, launcher + MyApps cards, portfolio entry.
