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


def project_text(card):
    # Do not count paths to related works as direct evidence.
    relations = [edge['text'] for edge in card.get('references', []) if 'text' in edge]
    return list(fragments(relations + [card.get(k, []) for k in (
        'id', 'title', 'subjects', 'focus', 'methods', 'resources', 'platforms',
        'aliases', 'scope', 'result', 'joint_result', 'open_question')]))


def members(section, record):
    """Separate shared language from evidence about any one member."""
    if section == 'sisters':
        return [record[k] for k in ('topic', 'shared', 'boundary')], record['members']
    if section == 'map':
        return [record[k] for k in ('name', 'question', 'check')], record['projects']
    cases = {}
    for item in record['cases']:
        cases.setdefault(item['project'], []).extend([item['setting'], item['finding']])
    return [record[k] for k in ('question', 'common_model', 'boundary')], cases


def search(phrases, subject=None, *, explain=False, open_only=False):
    index = read("index.json")
    if subject and subject not in index["subjects"]:
        raise ValueError("Unknown subject. Choose from " + ", ".join(index["subjects"]))
    queries = list(dict.fromkeys(words(p) for p in phrases))
    if any(not p for p in queries):
        raise ValueError("Use a word or phrase containing letters or numbers.")

    patterns = {q: re.compile(r"(?<!\w)" + re.escape(q) + (r"s?" if q[-1].isalpha()
                and not q.endswith('s') else '') + r"(?!\w)") for q in queries}

    def hits(fields):
        return [q for q in queries if any(patterns[q].search(value) for value in fields)]

    def paths(section):
        for p in sorted((ROOT / section).glob("*.json"), key=lambda f: f.name.casefold()):
            if p.stem != "index":
                yield p.relative_to(ROOT).as_posix(), read(p)

    records = {"projects": {}, "comparisons": {}, "sisters": {}, "map": {}}
    eligible = {}
    for name, card in paths('projects'):
        if subject and subject not in card['subjects']:
            continue
        if open_only and 'open_question' not in card:
            continue
        matches = hits(project_text(card))
        eligible[name] = matches
        if len(matches) == len(queries):
            label = card['open_question'] if open_only else card['focus']
            if explain:
                support = [card[k] for k in ('scope', 'joint_result', 'result', 'open_question')
                           if k in card and hits(list(fragments(card[k]['text'])))]
                support += [e for e in card.get('references', [])
                            if 'text' in e and hits(list(fragments(e['text'])))]
                if not support:
                    support = [card[k] for k in ('scope', 'joint_result', 'result') if k in card]
                records['projects'][name] = dict(label=label, matched=matches, evidence=support)
            else:
                records['projects'][name] = label
    if not open_only:
        for section in ('comparisons', 'sisters', 'map'):
            for name, data in paths(section):
                shared, per_member = members(section, data)
                common = hits(list(fragments(shared)))
                remaining = set(queries) - set(common)
                matched = {}
                for project, text in per_member.items():
                    if project not in eligible:
                        continue
                    direct = set(eligible[project]) | set(hits(list(fragments(text))))
                    if remaining <= direct:
                        matched[project] = sorted(direct)
                if matched:
                    label = data.get('topic') or data['question']
                    records[section][name] = (dict(label=label, shared=common, members=matched)
                                              if explain else label)
    return {k: v for k, v in records.items() if v}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("phrases", nargs="*", help="Match all phrases, ignoring punctuation and case")
    cli.add_argument("--subject", help="Use a subject ID from index.json")
    cli.add_argument("--project", help="Open an exact repository name")
    cli.add_argument("--explain", action="store_true", help="Show matching phrases by member")
    cli.add_argument("--open", action="store_true", help="Find source-stated open questions")
    args = cli.parse_args()
    if args.project is not None:
        if args.phrases or args.subject or args.open or args.explain:
            cli.error("Use --project alone.")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", args.project):
            cli.error("Use a repository name without its owner or extension.")
        project_path = ROOT / "projects" / (args.project + ".json")
        if not project_path.is_file():
            cli.error("No project with that name.")
        result = read(project_path)
    elif args.phrases or args.subject or args.open or args.explain:
        try:
            result = search(args.phrases, args.subject, explain=args.explain, open_only=args.open)
        except ValueError as e:
            cli.error(str(e))
    else:
        result = read("index.json")
    print(json.dumps(result, indent=2, ensure_ascii=False))
