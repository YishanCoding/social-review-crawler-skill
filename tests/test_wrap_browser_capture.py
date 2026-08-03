import importlib.util
import pathlib
import unittest


PATH = pathlib.Path(__file__).parents[1] / "skill/social-review-crawler/scripts/wrap_browser_capture.py"
SPEC = importlib.util.spec_from_file_location("wrap_browser_capture", PATH)
wrapper = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(wrapper)


class BrowserWrapperTests(unittest.TestCase):
    def test_accepts_public_comment_fields(self):
        wrapper.reject_sensitive_keys([{"author": "Example", "body": "Public comment"}])

    def test_rejects_nested_cookie_field(self):
        with self.assertRaisesRegex(ValueError, "sensitive key"):
            wrapper.reject_sensitive_keys([{"metadata": {"cookie_header": "redacted"}}])


if __name__ == "__main__":
    unittest.main()
