import importlib.util
import pathlib
import unittest


PATH = pathlib.Path(__file__).parents[1] / "skill/social-review-crawler/scripts/capture.py"
SPEC = importlib.util.spec_from_file_location("capture", PATH)
capture = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(capture)


class CaptureTests(unittest.TestCase):
    def test_reddit_thread_is_read_only_and_expands_comments(self):
        command = capture.build_command("reddit-thread", "https://reddit.com/r/x/comments/abc", 25)
        self.assertEqual(command[:3], ["opencli", "reddit", "read"])
        self.assertIn("--expand-more", command)
        self.assertNotIn("comment", command[:3])
        self.assertNotIn("reply", command[:3])

    def test_twitter_search_uses_json(self):
        command = capture.build_command("twitter-search", "example", 15)
        self.assertEqual(command[:3], ["opencli", "twitter", "search"])
        self.assertEqual(command[command.index("--format") + 1], "json")

    def test_keyword_can_discover_instagram_accounts_and_youtube_videos(self):
        instagram = capture.build_command("instagram-search", "example", 10)
        youtube = capture.build_command("youtube-search", "example", 10)
        self.assertEqual(instagram[:3], ["opencli", "instagram", "search"])
        self.assertEqual(youtube[:3], ["opencli", "youtube", "search"])

    def test_all_operations_are_allow_listed_read_commands(self):
        forbidden = {"comment", "reply", "like", "follow", "subscribe", "save", "message"}
        for operation in capture.OPERATIONS:
            command = capture.build_command(operation, "target", 10)
            self.assertTrue(forbidden.isdisjoint(command[:3]), operation)


if __name__ == "__main__":
    unittest.main()
