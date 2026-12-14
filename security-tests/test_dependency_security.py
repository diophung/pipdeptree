"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


class DependencySecurity(unittest.TestCase):
    def test_jinja2_tests_virtualenvs_testenv_req_txt(self):
        values = pins("tests/virtualenvs/testenv_requirements.txt", "jinja2")
        self.assertTrue(values, "Missing jinja2 tests/virtualenvs/testenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.11.3"))

    def test_werkzeug_tests_virtualenvs_testenv_req_txt(self):
        values = pins("tests/virtualenvs/testenv_requirements.txt", "werkzeug")
        self.assertTrue(values, "Missing werkzeug tests/virtualenvs/testenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.16.1"))

    def test_mako_tests_virtualenvs_testenv_req_txt(self):
        values = pins("tests/virtualenvs/testenv_requirements.txt", "mako")
        self.assertTrue(values, "Missing mako tests/virtualenvs/testenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.2.4"))

    def test_markupsafe_tests_virtualenvs_testenv_req_txt(self):
        values = pins("tests/virtualenvs/testenv_requirements.txt", "markupsafe")
        self.assertTrue(values, "Missing markupsafe tests/virtualenvs/testenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.1"))

    def test_flask_tests_virtualenvs_unsatisfiedenv_req_txt(self):
        values = pins("tests/virtualenvs/unsatisfiedenv_requirements.txt", "flask")
        self.assertTrue(values, "Missing flask tests/virtualenvs/unsatisfiedenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.4"))

    def test_jinja2_tests_virtualenvs_unsatisfiedenv_req_txt(self):
        values = pins("tests/virtualenvs/unsatisfiedenv_requirements.txt", "jinja2")
        self.assertTrue(values, "Missing jinja2 tests/virtualenvs/unsatisfiedenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.11.3"))

    def test_werkzeug_tests_virtualenvs_unsatisfiedenv_req_txt(self):
        values = pins("tests/virtualenvs/unsatisfiedenv_requirements.txt", "werkzeug")
        self.assertTrue(values, "Missing werkzeug tests/virtualenvs/unsatisfiedenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.16.1"))

    def test_markupsafe_tests_virtualenvs_unsatisfiedenv_req_txt(self):
        values = pins("tests/virtualenvs/unsatisfiedenv_requirements.txt", "markupsafe")
        self.assertTrue(values, "Missing markupsafe tests/virtualenvs/unsatisfiedenv_req.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.1.1"))


if __name__ == "__main__":
    unittest.main()
