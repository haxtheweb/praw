#!/usr/bin/env python3
"""Retranslate strings whose English was reworded after they were translated.

Run from the webcomponents root. The list of strings comes from the repo's own
check, scripts/translation-sources.mjs.

  python3 reworded.py list [--languages fr,de] [--out worklist.json]
      Writes { "strings": { "<id>": <English now> },
               "languages": { "<lang>": { "<id>": <outdated translation> } } }
      where <id> is "<namespace>:<key>".

  python3 reworded.py apply --map translations.json
      Map is { "<lang>": { "<id>": "<new translation>" } }. Replaces only those
      values. A blank one, one with different {placeholders} from the English, or
      one for a string that is not on the list is reported and not written.

Exit 0 if everything was written, else 1.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

from hax_settings import match, name_of

CHECK = os.path.join("scripts", "translation-sources.mjs")


def read(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def stale():
    if not os.path.isfile(CHECK):
        sys.exit(f"error: no {CHECK}; run from an up-to-date webcomponents root")
    run = subprocess.run(["node", CHECK, "--json"], capture_output=True, text=True)
    if run.returncode != 0:
        sys.exit(f"error: {CHECK} failed\n{run.stderr}")
    return json.loads(run.stdout)


def locale_files(namespace):
    """{language: path} for a namespace, English left out."""
    found = {}
    pattern = os.path.join("elements", "*", "locales", f"{glob.escape(namespace)}.*.json")
    for path in sorted(glob.glob(pattern)):
        language = os.path.basename(path)[len(namespace) + 1 : -len(".json")]
        if "." not in language and language != "en":
            found[language] = path
    return found


def find_entry(schema, entries, name):
    """(schema entry, locale entry) for a setting, or None."""
    # the check calls the default slot (named "") "slot"
    names = [
        (name_of(entry)[1] or name_of(entry)[0]) if name_of(entry) else str(i)
        for i, entry in enumerate(schema)
    ]
    if name not in names:
        return None
    at = names.index(name)
    found = match(schema, entries)[at]
    return None if found is None else (schema[at], entries[found])


def holder(data, key, english_file):
    """(object, field) that holds a key's text, or None."""
    setting = re.match(r"^settings\.(\w+)\[(.*?)\]\.(.+)$", key)
    if not setting:
        node = data
        fields = [key] if key in data else key.split(".")
    else:
        group, name, rest = setting.groups()
        schema = read(english_file)["settings"][group]
        entries = (data.get("settings") or {}).get(group) or []
        while True:
            pair = find_entry(schema, entries, name)
            if pair is None:
                return None
            source, node = pair
            # a field of a repeating item is a setting inside this one
            item = re.match(r"^properties\[(.*?)\]\.(.+)$", rest)
            if not item:
                break
            name, rest = item.groups()
            schema = source.get("properties") or []
            entries = node.get("properties") or []
        fields = rest.split(".")
    for field in fields[:-1]:
        node = node.get(field) if isinstance(node, dict) else None
    if isinstance(node, dict) and isinstance(node.get(fields[-1]), str):
        return node, fields[-1]
    return None


def cmd_list(args):
    only = set(args.languages.split(",")) if args.languages else None
    result = {"strings": {}, "languages": {}}
    for item in stale():
        ident = f"{item['namespace']}:{item['key']}"
        result["strings"][ident] = item["english"]
        for language, path in locale_files(item["namespace"]).items():
            if only and language not in only:
                continue
            found = holder(read(path), item["key"], item["file"])
            if found:
                result["languages"].setdefault(language, {})[ident] = found[0][found[1]]
    if args.out:
        write(args.out, result)
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    print(
        f"{len(result['strings'])} reworded string(s), {len(result['languages'])} language(s)",
        file=sys.stderr,
    )
    return 0


def cmd_apply(args):
    items = {f"{item['namespace']}:{item['key']}": item for item in stale()}
    files = {}
    problems = []
    changes = {}
    written = 0
    for language, values in sorted(read(args.map).items()):
        for ident, text in values.items():
            item = items.get(ident)
            if not item:
                problems.append(f"{language} {ident}: not on the list")
                continue
            if not isinstance(text, str) or not text.strip():
                problems.append(f"{language} {ident}: blank")
                continue
            holes = [sorted(re.findall(r"\{\w+\}", s)) for s in (item["english"], text)]
            if holes[0] != holes[1]:
                problems.append(f"{language} {ident}: placeholders differ from the English")
                continue
            if item["namespace"] not in files:
                files[item["namespace"]] = locale_files(item["namespace"])
            path = files[item["namespace"]].get(language)
            if not path:
                problems.append(f"{language} {ident}: no locale file")
                continue
            data = changes.setdefault(path, read(path) if path not in changes else None)
            found = holder(data, item["key"], item["file"])
            if not found:
                problems.append(f"{language} {ident}: the locale file has no such string")
                continue
            found[0][found[1]] = text.strip()
            written += 1
    for path, data in changes.items():
        write(path, data)
    print(f"wrote {written} translation(s) in {len(changes)} file(s)")
    for problem in problems:
        print(f"  not written: {problem}")
    return 1 if problems else 0


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list")
    listing.add_argument("--languages", help="comma-separated codes, default all")
    listing.add_argument("--out", help="write the worklist here instead of printing it")
    applying = commands.add_parser("apply")
    applying.add_argument("--map", required=True, help="path to translations JSON")
    args = parser.parse_args()
    return cmd_list(args) if args.command == "list" else cmd_apply(args)


if __name__ == "__main__":
    sys.exit(main())
