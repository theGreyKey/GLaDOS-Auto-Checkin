import unittest
from unittest.mock import Mock

import checkin


class CookieTests(unittest.TestCase):
    def test_arbitrary_names_and_values_are_accepted(self):
        for cookie in (
            "future:session=opaque-token",
            "renamed_auth=value==; arbitrary.signature=sig; empty=",
            "gld:accts=value; gld:sess=another-value",
            "old_name=value;",
        ):
            with self.subTest(cookie=cookie):
                self.assertTrue(checkin.validate_cookie(cookie)[0])

    def test_malformed_headers_are_rejected(self):
        for cookie in ("", " ; ", "missing-separator", "=value", "bad key=value",
                       "key=value\r\nOther: header", "key=value\x00"):
            with self.subTest(cookie=cookie):
                self.assertFalse(checkin.validate_cookie(cookie)[0])

    def test_checkin_sends_cookie_without_rewriting_fields(self):
        cookie = "future:session=opaque==; another_key=value; empty="
        headers = {**checkin.HEADERS_BASE, "cookie": cookie}
        session = Mock()
        session.post.return_value.json.return_value = {"code": 0, "message": "got 1 points"}
        self.assertEqual(checkin.checkin_request(session, headers)["code"], 0)
        session.post.assert_called_once_with(
            checkin.CHECKIN_URL, headers=headers, json=checkin.PAYLOAD, timeout=checkin.TIMEOUT)
        self.assertEqual(headers["cookie"], cookie)
        session.get.assert_not_called()


if __name__ == "__main__":
    unittest.main()
