import os
import re
import shutil
import subprocess
import tempfile
import unittest

BASE = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(BASE, "index.html")).read()
server = open(os.path.join(BASE, "server.py")).read()


class SnowGlobeTests(unittest.TestCase):
    def test_shake_permission_up_front(self):
        for s in ["Enable shake", "requestPermission", "Motion &amp; Orientation",
                  "How to fix", "devicemotion", "SHAKE_THRESHOLD"]:
            self.assertIn(s, html)

    def test_unlimited_shake(self):
        # Andrew (Dec 24, 2026): no one-shot lockout — shake unlimited,
        # amount only (direction made flakes cling to the sides),
        # more shake = more snow, again and again.
        for s in ["stormEnergy", "MAX_STORM_ENERGY", "launchBudget",
                  "whiteout", "stormName",
                  "SHAKE_DEBOUNCE_MS", "% settled",
                  "anti-cling", "shake(mag / 16)"]:
            self.assertIn(s, html)
        for banned in ["wait for it to settle", "shakeBtn.disabled",
                       "MIN_FALL_MS", "MAX_FALL_MS",
                       "Side-to-side shake", "Up-and-down shake",
                       "Toward-and-away shake", "lastShakeAxis",
                       "side to side, up and down", "launchShare",
                       "boosts airborne", "keeps flakes aloft"]:
            self.assertNotIn(banned, html)

    def test_natural_globe_more_snow(self):
        # Andrew (Dec 24, 2026): flakes must not all go to the top and
        # existing airborne flakes must not be boosted up again; instead
        # every shake brings out more flakes, count growing shake after
        # shake like a real globe.
        for s in ["spawnFlakes", "MAX_FLAKES", "flakeCount",
                  "not every flake goes up", "no upward boost, ever",
                  "count grows toward infinity", "come up from the bottom",
                  "Math.pow(Math.random(), 1.4)"]:
            self.assertIn(s, html)
        # The only vy decrement left is the glass-collision velocity kill.
        self.assertEqual(html.count("f.vy -="), 1)
        self.assertIn("f.vy -= dot * ny", html)

    def test_new_flakes_rise_from_bottom_and_compact_enable(self):
        # Andrew (Dec 24, 2026): new flakes come up from the bottom
        # instead of reappearing near the top; the enable-shake text box
        # is shrunk and centered so enabling needs no scroll.
        for s in ["f.y = groundY(f.x) - f.layer", "rise from the bottom",
                  "#permCard", "text-align: center",
                  "width: min(92vw, 420px)", "max-width: 36ch"]:
            self.assertIn(s, html)
        self.assertNotIn("0.48 - Math.pow(Math.random(), 1.35)", html)
        # Permission card sits above the globe: button visible, no scroll.
        self.assertLess(html.index('id="permCard"'), html.index('id="stage"'))

    def test_landed_flakes_disappear(self):
        # Andrew (Dec 24, 2026): when a flake lands at the bottom it
        # disappears into the snowfield, like a real 3D globe.
        for s in ["fade: 0", "f.fade = 1", "f.settled && f.fade <= 0",
                  "disappear into it", "like a real"]:
            self.assertIn(s, html)

    def test_scene_and_physics(self):
        for s in ["groundY", "terminal", "flutter", "Snow Globe",
                  "wakeLock", "vibrate", "env(safe-area-inset-top)", "prefers-reduced-motion"]:
            self.assertIn(s, html)

    def test_js_syntax(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node not available")
        script = re.search(r"<script>(.*)</script>", html, re.S).group(1)
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as fh:
            fh.write(script)
            path = fh.name
        try:
            result = subprocess.run([node, "--check", path],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
        finally:
            os.unlink(path)

    def test_family_photo_background(self):
        # Andrew (Dec 24, 2026): photo of the five Van Eks inside the
        # globe instead of the drawing; settled flakes subtract from
        # the total since shaking adds more.
        for s in ["familyPhoto", "/family.jpg", "Van Ek family photo",
                  "all five Van Eks stay visible", "airborneCount",
                  "subtract them from the"]:
            self.assertIn(s, html)
        for banned in ["Cabin.", "Snowman.", "Pine trees.", "function tree("]:
            self.assertNotIn(banned, html)
        self.assertIn('"/family.jpg"', server)
        self.assertIn("image/jpeg", server)
        photo = os.path.join(BASE, "family.jpg")
        self.assertTrue(os.path.exists(photo))
        with open(photo, "rb") as fh:
            self.assertEqual(fh.read(2), b"\xff\xd8")  # JPEG magic

    def test_new_flakes_reach_the_top(self):
        # Andrew (Dec 24, 2026): new flakes should go all the way to
        # the top, not just halfway before falling back down. Launch
        # speed is solved from the drag model so each new flake peaks
        # just inside the top of the glass at its own x.
        for s in ["launchSpeedForRise", "all the way to the top",
                  "ceilingY", "0.90 * 0.90 - f.x * f.x",
                  "peakY = ceilingY + Math.random() * 0.07"]:
            self.assertIn(s, html)
        self.assertNotIn("Math.pow(Math.random(), 1.55)", html)
        # Simulate the drag model: solved launch must crest near the
        # top (y ~ -0.90..-0.83 at center) from the snowfield (~0.55),
        # where the old max launch (~1.6) peaked halfway (~0.07).
        import math
        def rise_for(v, term):
            return v / 2.4 - (term / 2.4) * math.log(1 + v / term)
        def launch(rise, term):
            v = 2.4 * rise + term
            for _ in range(6):
                f = v / 2.4 - (term / 2.4) * math.log(1 + v / term) - rise
                v -= f / ((1 / 2.4) * (v / (v + term)))
            return v
        for term in (0.13, 0.215, 0.30):
            for peak in (-0.90, -0.865, -0.83):
                v = launch(0.55 - peak, term)
                self.assertAlmostEqual(0.55 - rise_for(v, term), peak, places=3)
        self.assertGreater(0.55 - rise_for(1.625, 0.215), 0.0)  # old: halfway

    def test_no_highlight_arc_or_duplicate_photo(self):
        # Andrew (Dec 24, 2026): the curved inner line (glass highlight
        # arc) and the picture being in there twice (blurred cover copy
        # peeking out at the top/sides) both go. Photo drawn once.
        self.assertEqual(html.count("ctx.drawImage(familyPhoto"), 1)
        for banned in ["blur(16px)", "coverW", "coverH", "shadowBlur",
                       "R * 0.88, Math.PI * 1.05", "Glass rim + highlight"]:
            self.assertNotIn(banned, html)
        for s in ["drawn exactly once", "curved inner highlight arc was removed",
                  "photoW = R * 2"]:
            self.assertIn(s, html)

    def test_fireworks_dispersal_and_header(self):
        # Andrew (Dec 24, 2026): header issues + flakes randomly disperse
        # like fireworks instead of going straight up, then fall naturally
        # at an edge of the globe.
        for s in ["burstVelocity", "random direction", "Fireworks dispersal",
                  "Hit an edge: outward motion dies"]:
            self.assertIn(s, html)
        self.assertNotIn("padding: 92px", html)
        self.assertNotIn("7rem", html)  # header-clearance padding gone in v1.11.0
        self.assertNotIn("f.vx = (Math.random() - 0.5) * 0.10", html)

    def test_top_snow_never_caps_at_halfway(self):
        # Andrew (Dec 24, 2026, screenshot at 3,129 flakes): snow worked
        # like wanted, then started capping at 50% height while shaking.
        # Causes: (1) burstVelocity split TOTAL speed across the fireworks
        # fan, so sideways flakes kept as little as 32% upward speed;
        # (2) spawnFlakes no-opped at MAX_FLAKES, so after ~60 shakes no
        # new top flakes ever spawned and only gentle settled lifts
        # (median peak y~0.40, ~0% reaching the top half) remained.
        for s in ["capping at 50%", "vy: -upSpeed", "recycle",
                  "never caps the height", "Math.tan(angle) * upSpeed",
                  "(0.92 + Math.random() * 0.28)"]:
            self.assertIn(s, html)
        for banned in ["(0.75 + Math.random() * 0.55)",
                       "while (spawned < n && flakes.length < MAX_FLAKES)",
                       "Math.sin(angle) * speed"]:
            self.assertNotIn(banned, html)
        # Simulate: with vy preserved, a solved top launch crests in the
        # top half even at the widest fan angle (sideways is capped and
        # does not subtract from vy).
        import math
        def rise_for(v, term):
            return v / 2.4 - (term / 2.4) * math.log(1 + v / term)
        def launch(rise, term):
            v = 2.4 * rise + term
            for _ in range(6):
                f = v / 2.4 - (term / 2.4) * math.log(1 + v / term) - rise
                v -= f / ((1 / 2.4) * (v / (v + term)))
            return v
        for term in (0.13, 0.215, 0.30):
            v = launch(0.55 - (-0.865), term) * 0.92  # weakest new factor
            self.assertLess(0.55 - rise_for(v, term), -0.5)
            # Old fan at widest angle kept only cos(1.25)=32% upward:
            self.assertGreater(0.55 - rise_for(v * math.cos(1.25), term), 0.0)

    def test_appified_no_header_globe_fills_window(self):
        # Aero app-ification (Dec 27, 2026): no name header/tagline/
        # footer, globe scales to the window, no scrollbar, auto
        # light/dark, and NO shake prompt on desktop — the enable
        # card only renders where a motion-permission API exists.
        for gone in ["<h1", 'class="sub"', "<footer",
                     "width: min(94vw, 560px)", "stageW * 1.18"]:
            self.assertNotIn(gone, html)
        self.assertIn("prefers-color-scheme: light", html)
        self.assertIn("color-scheme: light dark", html)
        self.assertIn("overflow: hidden", html)
        self.assertIn("height: 100dvh", html)
        self.assertIn("R = Math.min(W * 0.48, H / 2.3)", html)
        self.assertIn("ResizeObserver", html)
        self.assertIn('class="card hidden" id="permCard"', html)
        self.assertIn("needsMotionPermission", html)
        self.assertIn('if (needsMotionPermission) permCard.classList.remove("hidden")', html)
        self.assertIn("NO shake prompt on desktop", html)
        self.assertIn("tap the globe or hit Shake", html)

    def test_server_and_version(self):
        self.assertIn("8139", server)
        self.assertIn("/healthz", server)
        self.assertEqual(open(os.path.join(BASE, "VERSION")).read().strip(), "1.11.1")
        self.assertIn("v1.11.1", html)

    def test_shake_card_never_on_desktop(self):
        # Dec 27, 2026 wave-1 re-capture: the Enable-shake card showed
        # on desktop + maximized despite v1.11.0, because desktop
        # Chrome exposes DeviceMotionEvent.requestPermission in
        # secure contexts (headless Chrome 159 verified). The card
        # must require touch + iOS/iPadOS UA/platform + permission API.
        self.assertIn("appleTouchDevice", html)
        self.assertIn("const needsMotionPermission = isAppleTouch &&", html)
        self.assertNotIn(
            "const needsMotionPermission =\n  typeof DeviceMotionEvent", html)
        node = shutil.which("node")
        if not node:
            self.skipTest("node not available")
        helper = re.search(
            r"function appleTouchDevice\(.*?(?=\nconst isAppleTouch)",
            html, re.S).group(0)
        cases = [
            # ua, platform, maxTouchPoints, coarse, expected
            ("Mozilla/5.0 (X11; Linux x86_64) HeadlessChrome/159 Safari/537.36",
             "Linux x86_64", 0, False, False),          # capture harness
            ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/159 Safari/537.36",
             "Win32", 0, False, False),                 # desktop Chrome
            ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/159 Safari/537.36",
             "Win32", 10, True, False),                 # touchscreen laptop
            ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/605.1.15",
             "MacIntel", 0, False, False),              # desktop Safari
            ("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) Safari/604.1",
             "iPhone", 5, True, True),                  # iPhone Safari
            ("Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) Safari/604.1",
             "iPad", 5, True, True),                    # older iPad UA
            ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/605.1.15",
             "MacIntel", 5, True, True),                # iPadOS desktop UA
            ("Mozilla/5.0 (Linux; Android 15; Pixel 9) Chrome/159 Mobile Safari/537.36",
             "Linux armv8l", 5, True, False),           # Android: no prompt
        ]
        import json
        script = helper + "\nconst cases=" + json.dumps(
            [[c[0], c[1], c[2], c[3]] for c in cases]) + ";\n" + \
            "console.log(JSON.stringify(cases.map(c=>appleTouchDevice(...c))));"
        result = subprocess.run([node, "-e", script],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         [c[4] for c in cases])


if __name__ == "__main__":
    unittest.main()
