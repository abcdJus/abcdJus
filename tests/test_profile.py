"""Keep the two profile pages in sync with the public project list."""

import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://minseupkimportfolio.netlify.app/"
DEMOS = {"utkos", "utplanner", "timetodo"}
PUBLIC = {name + "-showcase" for name in DEMOS} | {"UTable", "campusUT", "campusTalk"}


class ProfileTest(unittest.TestCase):
    def test_project_links(self):
        for language, filename, translation in (
            ("ko", "README.md", "README.en.md"),
            ("en", "README.en.md", "README.md"),
        ):
            with self.subTest(language=language):
                page = (ROOT / filename).read_text(encoding="utf-8")
                links = set(re.findall(r"\]\(([^)]+)\)", page))
                self.assertIn(translation, links)
                self.assertIn("assets/profile.svg", links)
                suffix = "?lang=en" if language == "en" else ""
                expected = {f"{SITE}demos/{name}/{suffix}" for name in DEMOS}
                expected.update({SITE, "https://utable.netlify.app/", "https://campusut.netlify.app/"})
                repos, web = set(), set()
                for link in links:
                    if link in {translation, "assets/profile.svg"}:
                        self.assertTrue((ROOT / link).is_file())
                    elif link.startswith("https://github.com/abcdJus/"):
                        repos.add(urlsplit(link).path.split("/")[2])
                    else:
                        web.add(link)
                self.assertEqual(repos, PUBLIC)
                self.assertEqual(web, expected)

    def test_banner_is_self_contained(self):
        root = ET.parse(ROOT / "assets/profile.svg").getroot()
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertTrue(root.findtext("{*}title"))
        for node in root.iter():
            self.assertNotIn(node.tag.split("}")[-1], {"script", "foreignObject", "image"})
            for attr in node.attrib:
                self.assertFalse(attr.lower().startswith("on") or attr.endswith("href"))


if __name__ == "__main__":
    unittest.main()
