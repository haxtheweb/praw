#!/usr/bin/env bash
# Compile HAX's front-end build from webcomponents into WORK/, the same build/es6 tree the CDN serves:
# fetch WC_REPO@WC_REF, install, then run the build half of webcomponents' own `ubiquity` script, read from
# its package.json: every step up to and including wc-autoloader (today: hax-unbundled-build build, locales,
# vendor copies, CSS template minify, hax-unbundled-build minify, wc-autoloader, so wc-registry.json comes
# from the compiled tree and elements added on master load before the next ubiquity release), then the
# third-party license file. Reading the chain rather than copying it here keeps this in step when a step is
# added, renamed or replaced there (polymer build -> hax-unbundled-build broke the copied list). This is the
# build half of `ubiquity` in a throwaway checkout; it never publishes anything. Used by hax.cloud
# (ecosystem/build/site.sh). Needs git, node, yarn (v1), python3.
#
#   ecosystem/build/compile-webcomponents.sh WORK
#
# Leaves: WORK/build/es6/node_modules (the compiled tree), WORK/build/THIRD_PARTY_LICENSES,
# WORK/wc-registry.json and WORK/wc-registry-graph.json (also written into the haxcms-elements demo folder),
# and WORK/node_modules (the source packages, whose package.json files name each package's entry point).
#
# WC_REPO (default haxtheweb/webcomponents) and WC_REF (default master: a branch, tag or commit) set
# beforehand point the build at another source, e.g. a pull request branch.
set -euo pipefail
WORK="${1:?usage: compile-webcomponents.sh WORK}"
REPO="${WC_REPO:-haxtheweb/webcomponents}"
REF="${WC_REF:-master}"
START=$SECONDS
step() { echo "webcomponents [$((SECONDS - START))s]: $*"; }

rm -rf "$WORK" && mkdir -p "$WORK"
step "fetching $REPO@$REF"
cd "$WORK"
git init -q && git remote add origin "https://github.com/$REPO.git"
git fetch -q --depth 1 origin "$REF" && git checkout -q FETCH_HEAD
step "installing $(git rev-parse --short HEAD)"
# engines pins node 24; the build runs on what the project has (Vercel's Node can be newer). yarn v1 checks
# engines again on every `yarn run`, which --ignore-engines on install doesn't cover, so it is off for every
# yarn command here. HUSKY=0: no git hooks for a throwaway checkout.
export YARN_IGNORE_ENGINES=true
HUSKY=0 yarn install --frozen-lockfile --ignore-engines --non-interactive --network-timeout 600000 --silent
# webcomponents' own bins (hax-unbundled-build is a tools/* workspace) resolve as they do under `yarn run`
export PATH="$WORK/node_modules/.bin:$PATH"

# the build half of `ubiquity`: its `&&` steps up to and including wc-autoloader. Only `yarn run <script>`
# steps and the repo's own bins run; anything else stops the build rather than running unreviewed shell.
UBIQUITY_STEPS="$(node -e '
  const steps = String(require("./package.json").scripts.ubiquity || "").split("&&").map((x) => x.trim()).filter(Boolean)
  const end = steps.findIndex((x) => /^yarn run wc-autoloader\b/.test(x))
  if (end < 0) { console.error("webcomponents: no wc-autoloader step in its ubiquity script"); process.exit(1) }
  console.log(steps.slice(0, end + 1).join("\n"))
')"
while IFS= read -r cmd; do
  case "$cmd" in
    "yarn run "*) read -ra args <<< "${cmd#yarn run }"; step "${args[*]}"; yarn --ignore-engines run --silent "${args[@]}" ;;
    *)
      read -ra args <<< "$cmd"
      [ -x "$WORK/node_modules/.bin/${args[0]}" ] || { echo "webcomponents: ubiquity step '$cmd' is not a yarn script or a repo bin; not running it" >&2; exit 1; }
      step "$cmd"; "${args[@]}" ;;
  esac
done <<< "$UBIQUITY_STEPS"
node scripts/copy-dep-licenses.js
# webcomponents writes build/THIRD_PARTY_LICENSES.md now (THIRD_PARTY_LICENSES before); the sites keep
# serving it at build/THIRD_PARTY_LICENSES, so either name leaves that file
if [ ! -f build/THIRD_PARTY_LICENSES ] && [ -f build/THIRD_PARTY_LICENSES.md ]; then
  cp build/THIRD_PARTY_LICENSES.md build/THIRD_PARTY_LICENSES
fi
test -f build/THIRD_PARTY_LICENSES || { echo "webcomponents: no third-party license file in build/; not publishing" >&2; exit 1; }

python3 -I - "$WORK/wc-registry.json" <<'EOF'
import json, sys
reg = json.load(open(sys.argv[1]))
if len(reg) < 400 or "haxcms-site-builder" not in reg:
    sys.exit("wc-registry.json looks incomplete (%d tags); not publishing" % len(reg))
print("webcomponents: wc-registry.json has %d tags" % len(reg))
EOF
step "compiled $(git rev-parse --short HEAD)"
