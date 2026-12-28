"""Fields of a repeating item are extracted, applied, checked and retranslated.

Run: python3 -B scripts/test/item_fields_test.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SCRIPTS)

import reworded  # noqa: E402

SCHEMA = {
    "gizmo": {"title": "Quiz", "description": "Asks a question."},
    "settings": {
        "configure": [
            {"property": "question", "title": "Question", "inputMethod": "textfield"},
            {
                "property": "answers",
                "title": "Answers",
                "inputMethod": "array",
                "properties": [
                    {"property": "label", "title": "Answer", "inputMethod": "textfield"},
                    {
                        "property": "kind",
                        "title": "Kind",
                        "options": {"": "", "good": "Good", "bad": "Bad"},
                    },
                    {"property": "icon", "inputMethod": "iconpicker"},
                ],
            },
        ]
    },
}
OTHER = {"gizmo": {"title": "Other"}, "settings": {"configure": []}}


def write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


def read(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class ItemFields(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = os.path.join(self.tmp.name, "a-quiz")
        os.makedirs(os.path.join(self.dir, "lib"))
        os.makedirs(os.path.join(self.dir, "locales"))
        self.schema = os.path.join(self.dir, "lib", "a-quiz.haxProperties.json")
        write(self.schema, SCHEMA)
        write(os.path.join(self.dir, "lib", "a-other.haxProperties.json"), OTHER)
        with open(os.path.join(self.dir, "a-quiz.js"), "w", encoding="utf-8") as f:
            f.write('static get tag() { return "a-other"; }')
        self.languages = os.path.join(self.tmp.name, "languages.json")
        write(self.languages, {"en": "English", "fr": "French"})
        self.fr = os.path.join(self.dir, "locales", "a-quiz.haxProperties.fr.json")
        # as a pass before item fields left it, in an older order
        write(
            self.fr,
            {
                "gizmo": {"title": "Questionnaire", "description": "Pose une question."},
                "settings": {
                    "configure": [
                        {"property": "answers", "title": "Réponses"},
                        {"property": "question", "title": "La question"},
                    ]
                },
            },
        )

    def run_script(self, name, *args):
        return subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS, name), self.dir]
            + ["--namespace", "a-quiz.haxProperties", *args],
            capture_output=True,
            text=True,
        )

    def extract(self):
        run = self.run_script("extract_and_stub.py", "--languages", self.languages)
        self.assertEqual(run.returncode, 0, run.stderr)

    def apply(self, values):
        path = os.path.join(self.tmp.name, "map.json")
        write(path, {"fr": values})
        run = self.run_script("apply_translations.py", "--map", path)
        self.assertEqual(run.returncode, 0, run.stderr)

    def test_extract_adds_item_fields_and_keeps_translations(self):
        self.extract()
        question, answers = read(self.fr)["settings"]["configure"]
        self.assertEqual(question["title"], "La question")
        self.assertEqual(answers["title"], "Réponses")
        self.assertEqual(
            answers["properties"],
            [
                {"title": "Answer", "property": "label"},
                {
                    "title": "Kind",
                    "options": {"": "", "good": "Good", "bad": "Bad"},
                    "property": "kind",
                },
            ],
        )

    def test_extract_uses_the_named_blocks_schema_and_nothing_else(self):
        self.extract()
        self.assertEqual(
            sorted(os.listdir(os.path.join(self.dir, "locales"))),
            ["a-quiz.haxProperties.fr.json"],
        )

    def test_apply_with_a_partial_map_keeps_every_other_setting(self):
        self.apply({"settings.configure[1].properties[1].options.bad": "Mauvais"})
        question, answers = read(self.fr)["settings"]["configure"]
        self.assertEqual(question, {"title": "La question", "property": "question"})
        self.assertEqual(answers["title"], "Réponses")
        label, kind = answers["properties"]
        self.assertEqual(label, {"title": "Answer", "property": "label"})
        self.assertEqual(kind["options"], {"": "", "good": "Good", "bad": "Mauvais"})

    def test_apply_matches_item_fields_by_name(self):
        data = read(self.fr)
        data["settings"]["configure"][0]["properties"] = [
            {"property": "kind", "title": "Genre"},
            {"property": "label", "title": "Réponse"},
        ]
        write(self.fr, data)
        self.apply({"settings.configure[1].properties[1].options.good": "Bon"})
        label, kind = read(self.fr)["settings"]["configure"][1]["properties"]
        self.assertEqual((label["property"], label["title"]), ("label", "Réponse"))
        self.assertEqual((kind["property"], kind["title"]), ("kind", "Genre"))
        self.assertEqual(kind["options"]["good"], "Bon")

    def test_validate_reports_missing_then_untranslated_then_passes(self):
        run = self.run_script("validate.py")
        self.assertEqual(run.returncode, 1)
        self.assertIn("configure[1].properties[0].title: every language", run.stdout)
        self.assertNotIn("options.:", run.stdout)

        self.extract()
        run = self.run_script("validate.py")
        self.assertEqual(run.returncode, 1)
        self.assertNotIn("MISSING", run.stdout)
        self.assertIn("settings.configure[1].properties[0].title", run.stdout)

        item = "settings.configure[1].properties"
        self.apply(
            {
                f"{item}[0].title": "Réponse",
                f"{item}[1].title": "Genre",
                f"{item}[1].options.good": "Bon",
                f"{item}[1].options.bad": "Mauvais",
            }
        )
        run = self.run_script("validate.py")
        self.assertEqual(run.returncode, 0, run.stdout)

    def test_reworded_finds_an_item_field_by_name(self):
        self.extract()
        data = read(self.fr)
        for key, text in {
            "settings.configure[answers].properties[label].title": "Answer",
            "settings.configure[answers].properties[kind].options.bad": "Bad",
            "settings.configure[answers].title": "Réponses",
        }.items():
            node, field = reworded.holder(data, key, self.schema)
            self.assertEqual(node[field], text)
        gone = "settings.configure[answers].properties[gone].title"
        self.assertIsNone(reworded.holder(data, gone, self.schema))


if __name__ == "__main__":
    unittest.main()
