import io
import json
import unittest
from unittest.mock import patch
from urllib.error import URLError

import actualizaciones as a


def payload(tag="v0.2.1.7", **extra):
    return {
        "tag_name": tag,
        "html_url": a.RELEASE_ROOT + tag,
        "draft": False,
        "prerelease": False,
        "body": "New release",
        **extra,
    }


class FakeResponse(io.BytesIO):
    def __init__(self, data, url=a.API_URL, code=200):
        super().__init__(data)
        self.url = url
        self.code = code

    def geturl(self):
        return self.url

    def getcode(self):
        return self.code


class UpdatesTests(unittest.TestCase):
    def mock_fetch(self, data, url=a.API_URL, code=200):
        if not isinstance(data, bytes):
            data = json.dumps(data).encode("utf-8")
        with patch.object(a, "build_opener") as opener_factory:
            opener = opener_factory.return_value
            opener.open.return_value = FakeResponse(data, url, code)
            result = a.consultar()
            self.assertIsInstance(opener_factory.call_args.args[0], a._NoRedirect)
            req = opener.open.call_args.args[0]
            self.assertEqual(req.full_url, a.API_URL)
            self.assertEqual(req.get_method(), "GET")
            self.assertEqual(opener.open.call_args.kwargs["timeout"], a.TIMEOUT)
            self.assertNotIn("Authorization", dict(req.header_items()))
            return result

    def test_new_version(self):
        self.assertEqual(
            self.mock_fetch(payload()),
            a.Release("0.2.1.7", "New release", a.RELEASE_ROOT + "v0.2.1.7"),
        )

    def test_current_or_older(self):
        for tag in ("v0.2.1.6", "v0.2.1.5", "v0.1.8.9"):
            with self.subTest(tag=tag):
                self.assertIsNone(self.mock_fetch(payload(tag)))

    def test_numeric_version_comparison(self):
        self.assertEqual(self.mock_fetch(payload("v0.2.1.10")).version, "0.2.1.10")
        self.assertEqual(self.mock_fetch(payload("v0.10.0.0")).version, "0.10.0.0")

    def test_invalid_versions(self):
        for tag in ("v0.2.1.7-beta", "v0.2.1.7+build", "v00.2.1.7", "v0.2.2", "v0.2.1.7/../x", "v9999999999.0.0.0", "v0.2.1.\uff17"):
            with self.subTest(tag=tag), self.assertRaises(a.UpdateError):
                self.mock_fetch(payload(tag))

    def test_drafts_and_prereleases(self):
        for extra in ({"draft": True}, {"prerelease": True}, {"draft": "false"}, {"prerelease": None}):
            with self.subTest(extra=extra), self.assertRaises(a.UpdateError):
                self.mock_fetch(payload(**extra))

    def test_untrusted_release_urls(self):
        for url in (
            "http://github.com/fael001/SpoMusic/releases/tag/v0.2.1.7",
            "https://github.com.evil.invalid/fael001/SpoMusic/releases/tag/v0.2.1.7",
            "https://github.com/other/SpoMusic/releases/tag/v0.2.1.7",
            a.RELEASE_ROOT + "v0.2.1.7?download=1",
            a.RELEASE_ROOT + "v0.2.1.8",
        ):
            with self.subTest(url=url), self.assertRaises(a.UpdateError):
                self.mock_fetch(payload(html_url=url))

    def test_redirect_handler_blocks_all_destinations(self):
        handler = a._NoRedirect()
        for url in ("https://evil.invalid", "https://api.github.com/user", a.API_URL):
            with self.subTest(url=url), self.assertRaises(a.UpdateError):
                handler.redirect_request(None, None, 302, "", {}, url)

    def test_changed_response_url_detected(self):
        with self.assertRaises(a.UpdateError):
            self.mock_fetch(payload(), url="https://evil.invalid/")

    def test_http_error(self):
        with self.assertRaises(a.UpdateError):
            self.mock_fetch(payload(), code=403)

    def test_network_error(self):
        with patch.object(a, "build_opener") as opener:
            opener.return_value.open.side_effect = URLError("timeout")
            with self.assertRaises(a.UpdateError):
                a.consultar()

    def test_bad_json(self):
        for data in (b"bad json", b"\xff", b"[]", b"null"):
            with self.subTest(data=data), self.assertRaises(a.UpdateError):
                self.mock_fetch(data)

    def test_oversize_response(self):
        with self.assertRaises(a.UpdateError):
            self.mock_fetch(b"x" * (a.MAX_RESPONSE + 1))

    def test_notes_plain_and_bounded(self):
        result = self.mock_fetch(payload(body="<p>Notes &amp; fixes</p><script>alert(1)</script><img src='https://evil.invalid/collect'>\u202e\x00" + "a" * 5000))
        self.assertTrue(result.notas.startswith("Notes & fixes"))
        self.assertNotIn("<script>", result.notas)
        self.assertNotIn("alert(1)", result.notas)
        self.assertNotIn("evil.invalid", result.notas)
        self.assertNotIn("\u202e", result.notas)
        self.assertNotIn("\x00", result.notas)
        self.assertEqual(len(result.notas), a.MAX_NOTAS)
        self.assertTrue(result.notas.endswith("\u2026"))

    def test_missing_notes(self):
        self.assertEqual(self.mock_fetch(payload(body=None)).notas, "")


if __name__ == "__main__":
    unittest.main()