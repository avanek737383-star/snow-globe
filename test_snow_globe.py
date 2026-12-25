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
        for s in ["stormEnergy", "MAX_STORM_ENERGY", "launchShare",
                  "whiteout", "stormName",
                  "SHAKE_DEBOUNCE_MS", "% settled",
                  "the more you shake, the more snow",
                  "Anti-cling", "shake(mag / 16)"]:
            self.assertIn(s, html)
        for banned in ["wait for it to settle", "shakeBtn.disabled",
                       "MIN_FALL_MS", "MAX_FALL_MS",
                       "Side-to-side shake", "Up-and-down shake",
                       "Toward-and-away shake", "lastShakeAxis",
                       "side to side, up and down"]:
            self.assertNotIn(banned, html)

    def test_landed_flakes_disappear(self):
        # Andrew (Dec 24, 2026): when a flake lands at the bottom it
        # disappears into the snowfield, like a real 3D globe.
        for s in ["fade: 0", "f.fade = 1", "f.settled && f.fade <= 0",
                  "disappear into it", "like a real"]:
            self.assertIn(s, html)

    def test_scene_and_physics(self):
        for s in ["groundY", "terminal", "flutter", "Snow Globe",
                  "wakeLock", "vibrate", "92px", "prefers-reduced-motion"]:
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

    def test_server_and_version(self):
        self.assertIn("8139", server)
        self.assertIn("/healthz", server)
        self.assertEqual(open(os.path.join(BASE, "VERSION")).read().strip(), "1.2.0")
        self.assertIn("v1.2.0", html)


if __name__ == "__main__":
    unittest.main()
