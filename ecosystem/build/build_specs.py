"""HAX's specs at stable, versioned addresses on hax.cloud (https://github.com/haxtheweb/issues/issues/3473):

    python3 -I ecosystem/build/build_specs.py <site folder>

Each spec is copied, byte for byte, from its own repository at every release tag from FIRST_RELEASE on, so
the repository stays the source of truth and nothing is copied by hand into PRAW:

    /schemas/<spec>/<version>/<file>    a release; never changes once published
    /schemas/<spec>/latest/<file>       the newest release
    /schemas/index.json                 every spec, its versions and files (what /developers points to)

HAX releases every repository under one version (ubiquity), so one release number names the same moment
everywhere. A spec with no release yet is published from its default branch under latest/ only. Any git error
stops the build: a deploy must not quietly drop addresses people rely on.
"""
import json, os, re, shutil, subprocess, sys, tempfile

GH = "https://github.com/haxtheweb/"
FIRST_RELEASE = (26, 12, 0)
# id, title, repository, folder in it, file extensions, what it describes
SPECS = [
    ("jos", "JSON Outline Schema", "json-outline-schema", "schema", (".json",),
     "The outline every HAX site keeps in site.json, plus the HAXcms site folder contract."),
    ("haxcms-api", "HAXcms API (OpenAPI)", "haxcms-nodejs", "src/openapi", (".yaml", ".json"),
     "The site and system APIs both HAXcms backends implement, kept identical in haxcms-nodejs and haxcms-php."),
    ("waypoint", "Waypoint", "waypoint-schema", "schemas", (".json",),
     "How a Waypoint supplier lists the places it offers, and how each place that signs you in, stores or publishes a HAX site describes itself and its capabilities."),
    ("kit", "Kit", "kit-schema", "schemas", (".json",),
     "How a Kit supplier describes its Kits, hands a site to HAX and records where a site came from."),
]
VERSION = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")
SAFE_FILE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def release_tags(lines):
    """[(version tuple, tag)] for the release tags in `git ls-remote --tags` output, oldest first"""
    found = {}
    for line in lines.splitlines():
        ref = line.split("\t")[-1].strip()
        if not ref.startswith("refs/tags/") or ref.endswith("^{}"):
            continue
        tag = ref[len("refs/tags/"):]
        m = VERSION.match(tag)
        if m:
            v = tuple(int(x) for x in m.groups())
            if v >= FIRST_RELEASE:
                found[v] = tag
    return sorted(found.items())


def spec_files(folder, exts):
    """the spec's files in a checkout folder, top level only, with names safe to publish"""
    if not os.path.isdir(folder):
        return []
    return sorted(f for f in os.listdir(folder)
                  if f.endswith(exts) and SAFE_FILE.match(f) and os.path.isfile(os.path.join(folder, f)))


def publish(out, spec, checkouts):
    """copy one spec into <out>/schemas/<id>/. checkouts: [(label, folder)] oldest first, where label is a
    version string or "main"; the last one is also published as latest. Returns the spec's index entry."""
    sid, title, repo, sub, exts, about = spec
    base = os.path.join(out, "schemas", sid)
    versions = []
    for label, folder in checkouts:
        files = spec_files(os.path.join(folder, sub), exts)
        if not files:
            raise SystemExit(f"specs: {repo} {label} has no {'/'.join(exts)} files in {sub}/")
        targets = ([] if label == "main" else [label])
        if (label, folder) == checkouts[-1]:
            targets.append("latest")
        for target in targets:
            dest = os.path.join(base, target)
            os.makedirs(dest, exist_ok=True)
            for f in files:
                shutil.copyfile(os.path.join(folder, sub, f), os.path.join(dest, f))
        if label != "main":
            versions.append({"version": label, "files": [f"/schemas/{sid}/{label}/{f}" for f in files]})
        if (label, folder) == checkouts[-1]:
            latest = {"version": label, "files": [f"/schemas/{sid}/latest/{f}" for f in files]}
    return {"id": sid, "title": title, "description": about, "repository": GH + repo,
            "source": f"{GH}{repo}/tree/HEAD/{sub}", "latest": latest, "versions": list(reversed(versions))}


def checkout(work, repo, ref):
    """a shallow checkout of one tag (or the default branch when ref is None)"""
    dest = os.path.join(work, repo + "@" + (ref or "main"))
    args = ["clone", "-q", "--depth", "1"] + (["--branch", ref] if ref else []) + [GH + repo, dest]
    git(*args)
    return dest


def main(out):
    work = tempfile.mkdtemp()
    try:
        index = {"description": "HAX specs at stable addresses. A versioned address never changes; latest/ follows "
                                "the newest release. Each file is copied unchanged from the repository listed.",
                 "specs": []}
        for spec in SPECS:
            repo = spec[2]
            tags = release_tags(git("ls-remote", "--tags", GH + repo))
            if tags:
                checkouts = [(".".join(map(str, v)), checkout(work, repo, tag)) for v, tag in tags]
            else:
                checkouts = [("main", checkout(work, repo, None))]
            index["specs"].append(publish(out, spec, checkouts))
        with open(os.path.join(out, "schemas", "index.json"), "w") as fh:
            json.dump(index, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        n = sum(len(s["versions"]) or 1 for s in index["specs"])
        print(f"specs: {len(index['specs'])} specs, {n} published versions in {out}/schemas/")
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        raise SystemExit("usage: build_specs.py <site folder>")
    main(sys.argv[1])
