"""Offline regression checks for travel evidence and human edits."""

import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
from zoneinfo import ZoneInfo

from captions import export, merge
from index_album import coordinates, photo_time, stage

ZONE = ZoneInfo("America/New_York")
SITE = "https://journal.example/"
VISIT = dict(id="coffee", date="2026-04-03", time="Morning", title="Café", note="")
TRIP = [VISIT, dict(VISIT, id="return", note="First | second\n\n[More](https://example.org)")]


class Evidence(unittest.TestCase):
    def test_archive_uses_content_not_path_or_filename(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            out = root / "out"
            out.mkdir()
            with ZipFile(root / "trip.zip", "w") as z:
                z.writestr("../outside.jpg", b"one")
                z.writestr("album/outside.jpg", b"one")
                z.writestr("mom/outside.jpg", b"two")
                z.writestr(
                    "album/outside.jpg.json", json.dumps({"photoTakenTime": {"timestamp": "1234"}})
                )
            files, sidecars, _ = stage(root / "trip.zip", out)
            self.assertEqual(sorted(len(v["sources"]) for v in files.values()), [1, 2])
            self.assertFalse((root / "outside.jpg").exists())
            self.assertIn("album/outside.jpg.json", sidecars)

    def test_time_and_position_fallbacks(self):
        tags = {"DateTimeOriginal": "2026:12:25 02:13:00", "OffsetTimeOriginal": "+00:00"}
        self.assertEqual(photo_time(tags, {}, ZONE, ".jpg")[0], "2026-12-24T21:13:00-05:00")
        self.assertEqual(photo_time({}, {}, ZONE, ".jpg"), (None, None))
        self.assertEqual(photo_time({"CreateDate": "2026:12:24"}, {}, ZONE, ".jpg"), (None, None))
        sidecar = {
            "photoTakenTime": {"timestamp": "1704067200"},
            "geoDataExif": {"latitude": 0, "longitude": 22},
        }
        self.assertEqual(photo_time({}, sidecar, ZONE, ".jpg")[0], "2023-12-31T19:00:00-05:00")
        self.assertEqual(coordinates({}, sidecar), [0, 22])
        self.assertIsNone(coordinates({"GPSLatitude": 0, "GPSLongitude": 0}, {}))


class Captions(unittest.TestCase):
    def test_repeated_place_and_concurrent_edit(self):
        rows = export(TRIP, SITE).splitlines()
        rows[2] = rows[2].replace("|  |", "| <p>Worth it.</p><p>We stayed.</p> |")
        edited = "\n".join(rows[:2] + rows[2:][::-1])
        current = [VISIT, dict(TRIP[1], note="Local change", photos=["1"])]
        result = merge(current, TRIP, edited, SITE)
        self.assertEqual(result[0]["note"], "Worth it.\n\nWe stayed.")
        self.assertEqual(result[1], current[1])
        self.assertEqual(merge(result, TRIP, edited, SITE), result)
        self.assertEqual(merge(TRIP, TRIP, export(TRIP, SITE), SITE), TRIP)

    def test_invalid_edits_do_not_overwrite(self):
        table = export(TRIP, SITE)
        for bad in [
            table.replace("#coffee/", "#return/"),
            table.rsplit("\n", 1)[0],
            table.replace("Café", "Other"),
            table.replace("journal.example", "other.example"),
        ]:
            with self.assertRaises(ValueError):
                merge(TRIP, TRIP, bad, SITE)
        with self.assertRaisesRegex(ValueError, "both places"):
            merge(
                [dict(VISIT, note="Local"), TRIP[1]],
                TRIP,
                table.replace("|  |", "| Remote |"),
                SITE,
            )
        clear = export([VISIT, dict(TRIP[1], note="")], SITE)
        with self.assertRaisesRegex(ValueError, "clearing"):
            merge(TRIP, TRIP, clear, SITE)
        self.assertEqual(merge(TRIP, TRIP, clear, SITE, ["return"])[1]["note"], "")


if __name__ == "__main__":
    unittest.main()
