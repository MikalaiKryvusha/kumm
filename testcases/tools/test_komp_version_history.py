"""Small offline worktree. No external service and no game directory."""
from contextlib import contextmanager
from pathlib import Path
import tempfile
import unittest

from bs4 import BeautifulSoup
from PIL import Image
import komp_version_history as h


class History(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve() / "repo"
        self.out = self.root.parent / "archive"
        self.notes = self.root / h.NOTES
        self.notes.mkdir(parents=True)
        self.file = self.notes / "0.5.0.md"
        self.readme = self.root / "README.md"
        self.pic = self.notes / "picture.gif"
        Image.new("RGB", (4, 4), "red").save(self.pic, save_all=True,
            append_images=[Image.new("RGB", (4, 4), "blue")], duration=100)
        versions = h.UNTAGGED | {"0.5.0", "launcher-0.6.0"}
        for name in versions | {"0.6.0"}:
            (self.notes / (name + ".md")).write_text(
                "## Русский\n\nВ этой версии появилась новая иллюстрация.\n\n![Брума](picture.gif)\n\n"
                "## English\n\nThis version adds a new illustration.\n\n"
                '<img src="' + h.RAW + 'docs/releases/picture.gif" alt="Bruma">\n', encoding="utf8")
        text = ""
        for lang, (title, *headers) in h.LANGUAGES.items():
            text += f'<a href="#{title.lower().replace(" ", "-")}">{title}</a>\n\n## {title}\n\n'
            for i, heading in enumerate(headers):
                text += f"### {heading}\n\n| Version | Date | News |\n| --- | --- | --- |\n"
                for name in sorted(versions, key=h.key, reverse=True):
                    if name.startswith("launcher-") == bool(i):
                        version = name.removeprefix("launcher-")
                        text += (f"| [{version}]({h.SITE}/blob/main/{h.NOTES}{name}.md#{lang}) | "
                                 f"2026-12-11 | Update {name}. |\n")
                text += "\n"
            text += "## Links\n\n"
        self.readme.write_text(text, encoding="utf8")
        h.git(self.root, "init", "-q")
        h.git(self.root, "add", "--", "README.md", h.NOTES)
        h.git(self.root, "-c", "user.name=Test", "-c", "user.email=local@example.invalid",
              "-c", "commit.gpgSign=false", "commit", "-qm", "test fixture")
        h.git(self.root, "tag", "v0.5.0")
        self.run_archive()

    def run_archive(self, check=False):
        h.archive(self.root, self.out, "0.6.0", check=check)

    @contextmanager
    def reject(self, file, reason):
        original = file.read_bytes()
        yield
        with self.assertRaisesRegex(ValueError, reason):
            self.run_archive(check=True)
        file.write_bytes(original)
        self.run_archive(check=True)

    def test_inventory(self):
        with self.reject(self.file, "missing notes"):
            self.file.unlink()
        with self.reject(self.file, "missing english"):
            self.file.write_text("## Русский\n\n" + "слово " * 10, encoding="utf8")
        with self.reject(self.file, "empty русский"):
            self.file.write_text("## Русский\n\n## English\n\n" + "words " * 10, encoding="utf8")
        with self.assertRaisesRegex(ValueError, "row count"):
            h.archive(self.root, self.out, check=True)

    def test_unavailable_media(self):
        with self.reject(self.pic, "missing or external"):
            self.pic.unlink()
        for address in ("https://host.invalid/picture.gif", h.SITE + "/releases/download/v0.5.0/picture.gif",
                        "../untracked.gif", "//host.invalid/picture.gif", "../../../outside.gif"):
            with self.subTest(address=address), self.reject(self.file, "image|unsafe"):
                self.file.write_text(self.file.read_text("utf8").replace("(picture.gif)", f"({address})"), encoding="utf8")
        with self.reject(self.file, "missing or external"):
            self.file.write_text(self.file.read_text("utf8").replace(h.RAW, "https://host.invalid/"), encoding="utf8")

    def test_index(self):
        for old, new, why in (("0.5.0.md#english", "0.5.0.md#русский", "wrong history link"),
                              ("launcher-0.6.0.md#русский", "0.6.0.md#русский", "wrong history link"),
                              ("0.5.0.md#русский", "gone.md", "wrong history link"),
                              ("2026-12-11", "2026-12-12", "wrong date")):
            with self.subTest(old=old), self.reject(self.readme, why):
                self.readme.write_text(self.readme.read_text("utf8").replace(old, new, 1), encoding="utf8")

    def test_offline(self):
        self.run_archive()
        self.run_archive(check=True)
        for name in (self.out / "index.html", self.out / h.NOTES / "0.5.0.html", self.out / h.NOTES / "picture.gif"):
            with self.reject(name, "bad archive"):
                name.write_bytes(b"partial")
        with Image.open(self.out / h.NOTES / "picture.gif") as image:
            self.assertEqual(image.n_frames, 2)
        for file in self.out.rglob("*.html"):
            soup = BeautifulSoup(file.read_bytes(), "html.parser")
            for tag in soup.select("a[href],img[src]"):
                url = tag.get("href") or tag["src"]
                self.assertNotIn("://", url)
                path = url.split("#")[0]
                self.assertTrue(not path or (file.parent / path).is_file(), url)


if __name__ == "__main__":
    unittest.main()
