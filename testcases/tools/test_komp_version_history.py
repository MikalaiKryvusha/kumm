"""Small offline worktree. No external service and no game directory."""
from contextlib import contextmanager
import json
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
        versions = h.ARCHIVE_ONLY | {"0.5.0", "launcher-0.6.0"}
        for name in versions | {"0.6.0"}:
            (self.notes / (name + ".md")).write_text(
                "## Русский\n\nВ этой версии появилась новая иллюстрация.\n\n![Брума](picture.gif)\n\n"
                "## English\n\nThis version adds a new illustration.\n\n"
                '<img src="' + h.RAW + 'docs/releases/picture.gif" alt="Bruma">\n', encoding="utf8")
        self.history = self.root / h.HISTORY
        self.guide = self.root / "docs/guide/chapters.json"
        self.guide.parent.mkdir()
        images = self.root / "docs/media"
        (images / "history").mkdir(parents=True)
        for img in ("language-ru.svg", "language-en.svg"):
            (images / img).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"></svg>')
        for name in ("launcher-en", "launcher-ru", "pack-0.6.0", "pack-0.5.0"):
            Image.new("RGB", (4, 4), "red").save(images / "history" / (name + ".webp"))
        text = ""
        page, guide = "", {}
        for language, (title, pack, launcher) in h.LANGUAGES.items():
            lang = "en" if language == "english" else "ru"
            page += f'<a href="#{language}"><img src="media/language-{lang}.svg" alt="{language}"></a>\n'
            text += f'<a href="#{title.lower().replace(" ", "-")}">{title}</a>\n\n## {title}\n\n'
            text += f"[Timeline]({h.HISTORY}#{language})\n\n## Links\n\n"
        for language, (title, pack, launcher) in h.LANGUAGES.items():
            lang = "en" if language == "english" else "ru"
            entries = []
            guide[lang] = {"chapters": [{"title": title, "sections": entries}]}
            page += "\n## " + ("English" if lang == "en" else "Русский") + "\n"
            for name in ("0.6.0", "launcher-0.6.0", "0.5.0"):
                program = name.startswith("launcher-")
                label = (launcher if program else pack) + " " + name.removeprefix("launcher-")
                stamp = "December 11, 2026" if lang == "en" else "11 декабря 2026"
                if name == "0.6.0":
                    page += f"\n<!-- release {name} {lang}\n"
                    stamp = "@RELEASE_DATE@"
                line = f"{label} · {stamp}"
                entries.append({"title": label if name == "0.6.0" else line, "items": ["text"] * 3})
                preview = "launcher-" + lang if program else "pack-" + name
                page += (f"### {line}\n\n" + f'<img src="media/history/{preview}.webp" width="840" alt="image">\n\n'
                         f"- Text\n\n[Details](releases/{name}.md#{language})\n")
                if name == "0.6.0":
                    page += "-->\n"
                page += "\n"
        self.guide.write_text(json.dumps(guide), encoding="utf8")
        self.readme.write_text(text, encoding="utf8")
        self.history.write_text(page, encoding="utf8")
        h.git(self.root, "init", "-q")
        h.git(self.root, "add", "--", "README.md", "docs")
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
        with self.assertRaisesRegex(ValueError, "pending block"):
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
                              ("December 11, 2026", "2026-12-11", "date"),
                              ("pack-0.5.0.webp", "pack-0.5.0-ru.webp", "history picture"),
                              ("launcher-en.webp", "launcher-ru.webp", "launcher preview")):
            with self.subTest(old=old), self.reject(self.history, why):
                self.history.write_text(self.history.read_text("utf8").replace(old, new, 1), encoding="utf8")
        with self.reject(self.readme, "README history"):
            self.readme.write_text(self.readme.read_text("utf8").replace("VERSION_HISTORY", "broken"), encoding="utf8")
        with self.reject(self.guide, "guide differs"):
            guide = json.loads(self.guide.read_bytes())
            guide["ru"]["chapters"][0]["sections"][1]["image"] = "photo"
            self.guide.write_text(json.dumps(guide), encoding="utf8")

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
