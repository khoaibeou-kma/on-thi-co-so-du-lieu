"""Validate the public JSON bank and keep its offline HTML copy in sync."""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARRAY_BINDINGS = {
    "QUESTIONS": "questions",
    "INITIAL_EXAM_ITEMS": "examItems",
    "INITIAL_COLLECTIONS": "collections",
}
META_KEYS = ("revision", "deduplication", "transcriptionPolicy")


def validate(bank):
    if bank["schemaVersion"] != 1:
        raise ValueError("Expected schemaVersion 1")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", bank["driveFolderId"]):
        raise ValueError("Invalid driveFolderId")
    seen = set()
    for group in ("questions", "examItems"):
        for question in bank[group]:
            question_id = question["id"]
            options = question["options"]
            answer = question["answer"]
            if type(question_id) is not int or question_id in seen:
                raise ValueError(f"Invalid or duplicate question ID {question_id}")
            seen.add(question_id)
            if answer is not None and (group == "examItems" or answer not in options):
                raise ValueError(f"Question {question_id} has an invalid answer")
            if group == "questions" and not (question["question"] or question["image"]):
                raise ValueError(f"Question {question_id} has no prompt")


def js_literal(value):
    return (
        json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        .replace("<", r"\u003c")
        .replace("\u2028", r"\u2028")
        .replace("\u2029", r"\u2029")
    )


def sync(html, bank):
    bindings = {name: bank[key] for name, key in ARRAY_BINDINGS.items()}
    bindings["DRIVE_FOLDER_ID"] = bank["driveFolderId"]
    bindings["INITIAL_METADATA"] = {key: bank[key] for key in META_KEYS if key in bank}
    for name, value in bindings.items():
        pattern = rf"^(?P<declaration>const {name} = ).*;$"
        html, changes = re.subn(
            pattern,
            lambda match: match["declaration"] + js_literal(value) + ";",
            html,
            flags=re.M,
        )
        if changes != 1:
            raise ValueError(f"Expected exactly one declaration of {name}")
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update the embedded HTML data")
    args = parser.parse_args()
    bank = json.loads((ROOT / "ngan-hang-cau-hoi-csdl.json").read_text(encoding="utf-8"))
    validate(bank)
    path = ROOT / "index.html"
    existing = path.read_text(encoding="utf-8")
    updated = sync(existing, bank)
    if updated != existing:
        if not args.write:
            raise SystemExit("The HTML data is out of sync. Run scripts/sync_bank.py --write.")
        path.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Bank synchronized: {len(bank['questions'])} practice questions, {len(bank['examItems'])} review items.")


if __name__ == "__main__":
    main()
