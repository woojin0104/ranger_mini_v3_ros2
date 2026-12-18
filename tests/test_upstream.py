"""Offline checks for the shipped files. No ROS graph or CAN device is used."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'tests/upstream.json').read_text(encoding='utf8'))


class TestSource(unittest.TestCase):
    def test_upstream_git_blobs(self):
        for name, sha in MANIFEST['blobs'].items():
            data = (ROOT / name).read_bytes()
            h = hashlib.sha1(b'blob ' + str(len(data)).encode() + bytes([0]) + data)
            self.assertEqual(h.hexdigest(), sha, name)

    def test_runtime_files_are_listed(self):
        for path in (ROOT / 'src').rglob('*'):
            if path.suffix in {'.py', '.cpp', '.c', '.h', '.hpp', '.msg'}:
                self.assertIn(path.relative_to(ROOT).as_posix(), MANIFEST['blobs'])

    def test_v3_launch_only(self):
        paths = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / 'src').rglob('*.launch.*'))
        self.assertEqual(paths, ['src/ranger_base/launch/ranger_mini_v3.launch.py',
                                 'src/ranger_bringup/launch/ranger_mini_v3.launch.py'])
