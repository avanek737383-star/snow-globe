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

    def test_settle_lockout(self):
        # Andrew's rule: only shake again once the snow has died down.
        for s in ['state === "falling"', "Snow is still falling",
                  "wait for it to settle", "shakeBtn.disabled = true",
                  "shakeBtn.disabled = false", "SETTLE_EPSILON",
                  "MIN_FALL_MS", "MAX_FALL_MS", "% settled"]:
            self.assertIn(s, html)

    def test_scene_and_physics(self):
        for s in ["groundY", "terminal", "swirl", "Snow Globe",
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
        self.assertEqual(open(os.path.join(BASE, "VERSION")).read().strip(), "1.0.0")
        self.assertIn("v1.0.0", html)


if __name__ == "__main__":
    unittest.main()
