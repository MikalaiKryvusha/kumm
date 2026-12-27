"""komp_notes_media.py: whose picture is it. No network, no pack.

THREAT:         the picture of the next point is counted for a point that has none, the gate is green and the notes go out with a hole
PROVED-AGAINST: the reader of 24 December 2026, on the draft of 0.6.0 it gave the clip of the sword to the point about cold and rain
"""
from pathlib import Path
import runpy
import unittest

ITEMS = runpy.run_path(str(Path(__file__).with_name("komp_notes_media.py")))["items"]


class Notes(unittest.TestCase):
    def pictures(self, text):
        return [(words, pictures, reason) for _, words, pictures, reason in ITEMS("## Русский\n" + text)]

    def test_the_picture_of_the_next_point_is_not_mine(self):
        self.assertEqual(self.pictures("- **Дождь.** Капли.\n- **Меч.** Клавиша.\n  ![меч](media/key.webp)\n"),
                         [("Дождь.", [], ""), ("Меч.", ["media/key.webp"], "")])

    def test_a_picture_at_the_end_of_the_sentence_and_two_in_one_line(self):
        self.assertEqual(self.pictures("- **Лук.** Тень. ![лук](media/bow.webp)\n- **Ферма.** Грядки.\n  ![a](media/a.webp) ![b](media/b.webp) <!-- media #38 -->\n"),
                         [("Лук.", ["media/bow.webp"], ""), ("Ферма.", ["media/a.webp", "media/b.webp"], "")])

    def test_the_reason_stands_above_its_own_point(self):
        self.assertEqual(self.pictures("<!-- no picture: перемена в сроках -->\n- **Слуга.** Срок.\n- **Одежда.** Рубашки.\n"),
                         [("Слуга.", [], "перемена в сроках"), ("Одежда.", [], "")])

    def test_a_picture_behind_the_list_belongs_to_nobody(self):
        self.assertEqual(self.pictures("- **Часы.** Компас.\n\n![обложка](art/cover.webp)\n\n### Дальше\n"), [("Часы.", [], "")])

    def test_a_slot_that_waits_is_no_picture(self):
        self.assertEqual(self.pictures("- **Звери.** Олени.\n  <!-- media #28 ![олень](media/deer.webp) -->\n"), [("Звери.", [], "")])


if __name__ == "__main__":
    unittest.main()
