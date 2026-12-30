"""Video budgeting and staging tests with synthetic inputs only."""

import json
import tempfile
import unittest
from pathlib import Path

from prepare_videos import Clip, rates, select_files, target_rate


class VideoBudget(unittest.TestCase):
    def test_weight_and_audio_reserve(self):
        silent = Clip(Path("slow.mov"), 10, "", False, False)
        action = Clip(Path("fast.mov"), 30, "", True, False)
        low, high = rates([silent, action], [100_000, 1_200_000], 4_000_000)
        self.assertLess(low, high)
        self.assertGreaterEqual(low, 200)
        bits = (10 * low + 30 * high + 30 * 96 + 40 * 7.5) * 1_000
        self.assertLess(bits, 4_000_000 * 8)
        self.assertAlmostEqual(bits, 4_000_000 * 8 * 0.97, delta=20_000)
        self.assertEqual(rates([silent], [9000], 1_000_000), [768])

    def test_cap_individual_file_and_avoid_inflating_simple_clips(self):
        clip = Clip(Path("short.mov"), 10, "", True, False)
        self.assertEqual(target_rate(clip, 6000, 1_000_000, 5_000_000), 658)
        self.assertEqual(target_rate(clip, 6000, 25_000_000, 500_000), 800)
        with self.assertRaisesRegex(ValueError, "Per-file"):
            target_rate(clip, 6000, 10_000, 500_000)

    def test_reject_unusable_budget(self):
        with self.assertRaisesRegex(ValueError, "Budget"):
            rates([Clip(Path("long.mov"), 300, "", True, False)], [100], 1_000_000)

    def test_apply_exclusions_and_require_staged_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            manifest = folder / "album.json"
            keys = ["a" * 24, "b" * 24]
            items = [{"kind": "video", "id": key, "file": key + ".mp4"} for key in keys]
            for item in items:
                (folder / item["file"]).touch()
            manifest.write_text(json.dumps({"items": items + [{"kind": "photo"}]}))
            self.assertEqual(select_files(folder, [keys[0]]), [folder / items[1]["file"]])
            for omissions in [["unknown"], keys]:
                with self.assertRaises(ValueError):
                    select_files(folder, omissions)
            items[0]["file"] = "../" + items[0]["file"]
            manifest.write_text(json.dumps({"items": items}))
            with self.assertRaisesRegex(ValueError, "Invalid"):
                select_files(folder, [])
