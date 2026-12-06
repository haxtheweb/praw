"""Checks for ecosystem/build/build_specs.py, with no network: python3 -I ecosystem/test/specs-check.py

- only release tags from FIRST_RELEASE on are published, peeled tags and other refs are ignored
- every release gets its own folder, the newest is also latest/, and the index lists newest first
- a spec with no release is published from its default branch under latest/ only
- files are copied unchanged, and only spec files with safe names at the folder's top level are published
- a release with no spec files stops the build
"""
import importlib.util, json, os, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = os.path.join(os.path.dirname(HERE), "build", "build_specs.py")
spec = importlib.util.spec_from_file_location("build_specs", STEP)
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

# tags
ls = "\n".join([
    "a\trefs/tags/v26.11.0", "b\trefs/tags/v26.12.0", "c\trefs/tags/v26.12.0^{}", "d\trefs/tags/26.13.1",
    "e\trefs/tags/v27.0.0-beta", "f\trefs/heads/main", "g\trefs/tags/release-notes",
])
assert S.release_tags(ls) == [((26, 12, 0), "v26.12.0"), ((26, 13, 1), "26.13.1")], S.release_tags(ls)

def repo(root, name, files):
    d = os.path.join(root, name, "schemas")
    os.makedirs(os.path.join(d, "nested"), exist_ok=True)
    for f, body in files.items():
        with open(os.path.join(d, f), "w") as fh: fh.write(body)
    with open(os.path.join(d, "nested", "deep.json"), "w") as fh: fh.write("{}")
    return os.path.join(root, name)

TEST = ("demo", "Demo", "demo-schema", "schemas", (".json",), "A demo spec.")
with tempfile.TemporaryDirectory() as root:
    out = os.path.join(root, "site"); os.makedirs(out)
    old = repo(root, "old", {"a.schema.json": '{"v": 1}', "notes.md": "x", "-bad.json": "{}"})
    new = repo(root, "new", {"a.schema.json": '{"v": 2}', "b.schema.json": '{"b": 1}'})
    entry = S.publish(out, TEST, [("26.12.0", old), ("26.13.1", new)])
    base = os.path.join(out, "schemas", "demo")
    assert open(os.path.join(base, "26.12.0", "a.schema.json")).read() == '{"v": 1}'
    assert open(os.path.join(base, "26.13.1", "a.schema.json")).read() == '{"v": 2}'
    assert open(os.path.join(base, "latest", "a.schema.json")).read() == '{"v": 2}'
    assert sorted(os.listdir(os.path.join(base, "26.12.0"))) == ["a.schema.json"], "only safe top-level spec files"
    assert entry["latest"]["version"] == "26.13.1"
    assert [v["version"] for v in entry["versions"]] == ["26.13.1", "26.12.0"], "newest first"
    assert entry["latest"]["files"] == ["/schemas/demo/latest/a.schema.json", "/schemas/demo/latest/b.schema.json"]

    out2 = os.path.join(root, "site2"); os.makedirs(out2)
    entry = S.publish(out2, TEST, [("main", new)])
    assert entry["versions"] == [] and entry["latest"]["version"] == "main"
    assert sorted(os.listdir(os.path.join(out2, "schemas", "demo"))) == ["latest"], "no release folder for main"

    empty = os.path.join(root, "empty", "schemas"); os.makedirs(empty)
    try:
        S.publish(out2, TEST, [("26.12.0", os.path.join(root, "empty"))])
        raise AssertionError("a release with no spec files must stop the build")
    except SystemExit:
        pass

print("specs-check: ok")
