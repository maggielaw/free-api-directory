#!/usr/bin/env python3
"""Tests for freeapi.py and data/apis.json. Run: python3 -m unittest discover tests"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import freeapi  # noqa: E402

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "apis.json")
FORBIDDEN_FIELDS = {"connected", "has_key", "key_count", "last_test_ok",
                    "last_test_http_status", "last_tested_at", "updated_at",
                    "api_key", "key", "token"}


class TestData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(DATA, encoding="utf-8") as fh:
            cls.data = json.load(fh)
        cls.apis = cls.data["apis"]

    def test_count(self):
        self.assertEqual(len(self.apis), 53)

    def test_required_fields(self):
        for api in self.apis:
            for field in ("name", "category", "status", "free_quota",
                          "daily_limit", "access_rule"):
                self.assertTrue(api.get(field), "%s missing %s" % (api, field))

    def test_no_personal_fields(self):
        for api in self.apis:
            self.assertFalse(FORBIDDEN_FIELDS & set(api), api["name"])

    def test_unique_names(self):
        names = [a["name"] for a in self.apis]
        self.assertEqual(len(names), len(set(names)))

    def test_ended_offers_not_active(self):
        by_name = {a["name"]: a for a in self.apis}
        self.assertNotEqual(by_name["Meta Muse Ember 1.1"]["status"], "active")
        self.assertNotEqual(by_name["Inception Mercury"]["status"], "active")


class TestCliLogic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _meta, cls.apis = freeapi.load_apis(DATA)

    def test_category_filter(self):
        ai = freeapi.apply_filters(self.apis, category="AI Models")
        self.assertEqual(len(ai), 25)

    def test_no_checkin_filter(self):
        result = freeapi.apply_filters(self.apis, no_checkin=True)
        self.assertTrue(all(not a["needs_checkin"] for a in result))
        self.assertNotIn("Volcengine Ark", [a["name"] for a in result])

    def test_no_card_filter(self):
        result = freeapi.apply_filters(self.apis, no_card=True)
        self.assertNotIn("Cerebras", [a["name"] for a in result])

    def test_search(self):
        hits = [a["name"] for a in self.apis if freeapi.matches(a, "weather")]
        self.assertIn("OpenWeather", hits)

    def test_find_one_partial(self):
        self.assertEqual(freeapi.find_one(self.apis, "openrouter")["name"],
                         "OpenRouter")

    def test_main_exit_codes(self):
        self.assertEqual(freeapi.main(["--data", DATA, "categories"]), 0)
        self.assertEqual(freeapi.main(["--data", DATA, "show", "no-such-api"]), 1)


if __name__ == "__main__":
    unittest.main()
