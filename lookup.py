"""Read the local scientific index. Requires Python 3.9 or later."""
from pathlib import Path
import argparse
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parent


def read(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def words(s):
    return re.sub(r"[\W_]+", " ", unicodedata.normalize("NFKC", s).casefold()).strip()


def fragments(record):
    if isinstance(record, str):
        if not record.startswith("https://"):
            yield words(record)
    elif isinstance(record, list):
        for value in record:
            yield from fragments(value)
    elif isinstance(record, dict):
        for value in record.values():
            yield from fragments(value)


def search(phrases, subject):
    index = read("index.json")
    if subject and subject not in index["subjects"]:
        raise ValueError("Unknown subject. Choose from " + ", ".join(index["subjects"]))
    phrases = [words(phrase) for phrase in phrases]
    if any(not p for p in phrases):
        raise ValueError("Use a word or phrase containing letters or numbers.")
    records = {"comparisons": {}, "map": {}, "sisters": {}, "projects": {}}
    allowed = None
    for section in reversed(records):
        for p in sorted((ROOT / section).glob("*.json"), key=lambda f: f.name.casefold()):
            if p.stem == "index":
                continue
            data = read(p)
            name = p.relative_to(ROOT).as_posix()
            if section == "projects":
                if subject and subject not in data["subjects"]:
                    continue
                if allowed is None:
                    allowed = set()
                allowed.add(name)
                label = data["focus"]
            elif section == "sisters":
                if subject and not set(data["members"]).intersection(allowed or ()):
                    continue
                label = data["topic"]
            elif section == "map":
                if subject and not set(data["projects"]).intersection(allowed or ()):
                    continue
                label = data["question"]
            else:
                if subject and not any(r["project"] in (allowed or ()) for r in data["cases"]):
                    continue
                label = data["question"]
            haystack = list(fragments(data))
            if all(any(q in text for text in haystack) for q in phrases):
                records[section][name] = label
    return {k: v for k, v in records.items() if v}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("phrases", nargs="*", help="Match all phrases, ignoring punctuation and case")
    cli.add_argument("--subject", help="Use a subject ID from index.json")
    cli.add_argument("--project", help="Open an exact repository name")
    args = cli.parse_args()
    if args.project is not None:
        if args.phrases or args.subject:
            cli.error("Use --project alone.")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", args.project):
            cli.error("Use a repository name without its owner or extension.")
        project_path = ROOT / "projects" / (args.project + ".json")
        if not project_path.is_file():
            cli.error("No project with that name.")
        result = read(project_path)
    elif args.phrases or args.subject:
        try:
            result = search(args.phrases, args.subject)
        except ValueError as e:
            cli.error(str(e))
    else:
        result = read("index.json")
    print(json.dumps(result, indent=2, ensure_ascii=False))
