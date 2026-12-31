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


def publication_terms(card):
    pub = card.get('publication')
    if not pub:
        return []
    identifier = pub['arxiv']
    base = identifier.split('v')[0]
    terms = [pub['title'], identifier, base, 'arXiv ' + identifier, 'arXiv ' + base]
    if 'doi' in pub:
        terms.extend([pub['doi'], 'doi ' + pub['doi']])
    return terms


def project_text(card):
    # Do not count paths to related works as direct evidence.
    relations = [edge['text'] for edge in card.get('references', []) if 'text' in edge]
    return list(fragments(publication_terms(card) + relations + [card.get(k, []) for k in (
        'id', 'title', 'subjects', 'focus', 'methods', 'resources', 'platforms',
        'aliases', 'summary', 'scope', 'result', 'joint_result', 'open_question')]))


def members(section, record):
    """Separate shared language from evidence about any one member."""
    if section == 'sisters':
        return [record[k] for k in ('topic', 'shared', 'boundary')], record['members']
    if section == 'map':
        return [record[k] for k in ('name', 'question', 'check')], record['projects']
    if section in ('routes', 'methods'):
        fields, entries, key = (('distinction',), 'cases', 'why') if section == 'routes' else (
            ('name', 'requires', 'yields', 'limits'), 'applications', 'use')
        shared = [record[k] for k in ('question', 'aliases', *fields)]
        return shared, {item['project']: item[key] for item in record[entries]}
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

    records = {"projects": {}, "comparisons": {}, "sisters": {}, "map": {}, "routes": {}, "methods": {}}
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
                if hits(list(fragments(publication_terms(card)))):
                    support.append(card['publication'])
                if 'summary' in card and (not support or hits(list(fragments(card['summary'])))):
                    support.append(card['summary'])
                if not support:
                    support = [card[k] for k in ('scope', 'joint_result', 'result') if k in card]
                records['projects'][name] = dict(label=label, matched=matches, evidence=support)
            else:
                records['projects'][name] = label
    if not open_only:
        for section in ('comparisons', 'sisters', 'map', 'routes', 'methods'):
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


# Question lookup is approximate. Keep exact phrase search separate.
STOP = set("a an and any are as at be by can could do does for from has have how i if in is it "
           "many may more much my of on or our possible should than that the their there they this best give need me let been nearly "
           "to under use using want we what when where which while why will with would you".split())


def terms(text):
    return {w[:-1] if len(w) > 4 and w.endswith('s') and not w.endswith(('ss', 'is', 'us', 'ies')) else w
            for w in words(text).split() if w not in STOP}


def ask(text, subject=None, limit=6):
    """Find guides or projects by word overlap. Never pool member evidence."""
    query = terms(text)
    if not query or not 1 <= limit <= 20:
        raise ValueError('Supply scientific terms and a limit from 1 to 20.')
    index = read('index.json')
    if subject and subject not in index['subjects']:
        raise ValueError('Unknown subject.')
    cards = set()
    rows = []

    def add(path, question, extra, item, evidence, project):
        label = terms(question)
        other = terms(' '.join(fragments(extra)))
        hit = query & (label | other)
        if len(hit) < min(2, len(query)) or 3 * len(hit) < len(query):
            return
        score = (2 * len(hit) + len(query & label)) / (len(query) + 0.1 * len(label - query))
        row = dict(record=path, matched=sorted(hit),
                   project=project, **item, evidence=evidence)
        if 'open_question' not in item:
            row['question' if question.endswith('?') else 'title'] = question
        rows.append((score, row))

    for path in sorted((ROOT / 'projects').glob('*.json')):
        card = read(path)
        if subject and subject not in card['subjects']:
            continue
        name = path.relative_to(ROOT).as_posix()
        cards.add(name)
        if 'publication' in card:
            pub = card['publication']
            add(name, pub['title'], publication_terms(card), {'publication': pub},
                pub['evidence'], name)
        s = card.get('summary')
        if s:
            # Score each passage on its own. An open question or method reuse
            # must never surface with an unrelated answer or source range.
            labels = [card.get(k, []) for k in ('title', 'aliases', 'methods', 'focus')]
            add(name, s['question'], labels + [s],
                dict(answer=s['answer'], limits=s['limits']), s['evidence'], name)
            for key in ('result', 'joint_result', 'open_question'):
                if key in card:
                    item = card[key]
                    add(name, item['text'] if key == 'open_question' else card['title'],
                        [card['title'], item['text']], {key: item['text']}, item['evidence'], name)
            for ref in card.get('references', []):
                if ref['kind'] == 'uses_method' and 'text' in ref:
                    add(name, card['title'], [ref['text']], dict(uses_method=ref['text'],
                        source=ref['project']), ref['evidence'], name)
    for section, group, key, boundary in (('routes', 'cases', 'why', 'distinction'),
                                          ('methods', 'applications', 'use', 'limits')):
        for path in index.get(section, {}):
            data = read(path)
            for pair in data[group]:
                name = pair['project']
                if name in cards:
                    add(path, data['question'], [data['aliases'], data.get('name', ''), pair[key]],
                        {key: pair[key], boundary: data[boundary]}, pair['evidence'], name)
    # Each guide gets one example and a path to all its alternative models.
    top = {}
    for _, row in sorted(rows, key=lambda x: (-x[0], x[1]['record'], x[1]['project'])):
        top.setdefault(row['record'], row)
    return list(top.values())[:limit]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("phrases", nargs="*", help="Match all phrases, ignoring punctuation and case")
    cli.add_argument("--subject", help="Use a subject ID from index.json")
    cli.add_argument("--project", help="Open an exact repository name")
    cli.add_argument("--explain", action="store_true", help="Show matching phrases by member")
    cli.add_argument("--open", action="store_true", help="Find source-stated open questions")
    cli.add_argument("--ask", help="Find related questions, model distinctions and methods")
    cli.add_argument("--limit", type=int, help="Maximum question matches, 1 to 20 (default 6)")
    args = cli.parse_args()
    if args.limit is not None and args.ask is None:
        cli.error("Use --limit with --ask.")
    if args.ask is not None:
        if args.phrases or args.open or args.explain or args.project is not None:
            cli.error("Use --ask alone or with --subject and --limit.")
        try:
            result = ask(args.ask, args.subject, 6 if args.limit is None else args.limit)
        except ValueError as e:
            cli.error(str(e))
    elif args.project is not None:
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
