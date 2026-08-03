import importlib.util
import json
import pathlib
import tempfile
import unittest


PATH = pathlib.Path(__file__).parents[1] / "skill/social-review-crawler/scripts/merge_captures.py"
SPEC = importlib.util.spec_from_file_location("merge_captures", PATH)
merge_captures = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(merge_captures)


class MergeTests(unittest.TestCase):
    def test_extracts_envelope(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "capture.json"
            path.write_text(json.dumps({"platform": "reddit", "records": [{"id": "1"}]}))
            platform, records = merge_captures.extract(path)
            self.assertEqual(platform, "reddit")
            self.assertEqual(records, [{"id": "1"}])

    def test_extracts_raw_list(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "capture.json"
            path.write_text(json.dumps([{"id": "1"}]))
            platform, records = merge_captures.extract(path)
            self.assertIsNone(platform)
            self.assertEqual(records, [{"id": "1"}])


if __name__ == "__main__":
    unittest.main()
