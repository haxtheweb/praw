#!/usr/bin/env node
/**
 * Copyright 2026 The Pennsylvania State University
 * @license Apache-2.0, see LICENSE for full text.
 *
 * Builds the release-wide third-party notices for a HAX release from the
 * CycloneDX SBOM (sbom.cdx.json) each repository attaches to its GitHub
 * release, and writes procurement/notices/HAX-<version>-third-party.md.
 *
 * Usage:
 *   node scripts/build-release-notices.mjs --version 26.12.0
 *   node scripts/build-release-notices.mjs --version 26.12.0 --tag webcomponents=v26.12.1
 *   node scripts/build-release-notices.mjs --version 26.12.0 --sbom-dir ./sboms
 *   node scripts/build-release-notices.mjs --version 26.12.0 --sbom create=./create.cdx.json
 *
 * With --sbom-dir it reads <dir>/<repo>.json instead of downloading, and
 * --sbom does that for one repository whose release has no SBOM yet. A
 * GITHUB_TOKEN in the environment is used when set (public releases need none).
 *
 * A component the SBOM gives no license for is looked up on the npm registry,
 * then in READ_BY_HAND below. The summary says how many came from each, and
 * anything still unknown is listed as "not recorded", so the notices never
 * look more complete than the evidence is. HAX's own @haxtheweb packages are
 * left out: they are Apache-2.0 and not third-party.
 */
import { writeFileSync, readFileSync, existsSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const REPOS = ["webcomponents", "haxcms-nodejs", "haxcms-php", "create"];

// Unpublished workspace folders in webcomponents (demo and screenshot tooling).
const OWN_FOLDERS = new Set(["haxtheweb", "haxcms-customizations", "hax-theme-screenshot-automation"]);
const isOwn = (c) => c.group === "@haxtheweb" || String(c.name).startsWith("@haxtheweb/") || (!c.group && OWN_FOLDERS.has(c.name));

// Old packages whose npm record has no usable license field. Each was read from
// the license file, README or package.json inside that exact version's tarball.
const READ_BY_HAND = {
  "indexof@0.0.1": "MIT",
  "only@0.0.2": "MIT",
};

function args(argv) {
  const out = { tags: {}, sboms: {} };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--version") out.version = argv[++i];
    else if (a === "--sbom-dir") out.sbomDir = argv[++i];
    else if (a === "--tag") {
      const [repo, tag] = String(argv[++i]).split("=");
      out.tags[repo] = tag;
    } else if (a === "--sbom") {
      const [repo, file] = String(argv[++i]).split("=");
      out.sboms[repo] = file;
    } else if (a === "--out") out.out = argv[++i];
  }
  if (!out.version || !/^\d+\.\d+\.\d+$/.test(out.version)) {
    throw new Error("--version <year.month.patch> is required, e.g. 26.12.0");
  }
  return out;
}

async function gh(path, accept = "application/vnd.github+json") {
  const headers = { Accept: accept, "User-Agent": "praw-release-notices" };
  if (process.env.GITHUB_TOKEN) headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
  const res = await fetch(`https://api.github.com/${path}`, { headers });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`GitHub ${res.status} for ${path}`);
  return accept.includes("json") ? res.json() : res.text();
}

async function loadSbom(repo, tag, sbomDir, file) {
  if (file) return { sbom: JSON.parse(readFileSync(file, "utf8")), tag };
  if (sbomDir) {
    const file = join(sbomDir, `${repo}.json`);
    return existsSync(file) ? { sbom: JSON.parse(readFileSync(file, "utf8")), tag } : { sbom: null, tag };
  }
  const rel = await gh(`repos/haxtheweb/${repo}/releases/tags/${tag}`);
  if (!rel) return { sbom: null, tag, missing: "no GitHub release for this tag" };
  const asset = (rel.assets || []).find((a) => a.name === "sbom.cdx.json");
  if (!asset) return { sbom: null, tag, missing: "the release has no sbom.cdx.json" };
  const text = await gh(`repos/haxtheweb/${repo}/releases/assets/${asset.id}`, "application/octet-stream");
  return { sbom: JSON.parse(text), tag };
}

function licenseOf(c) {
  const names = (c.licenses || [])
    .map((l) => l.expression || (l.license && (l.license.id || l.license.name)))
    .filter(Boolean);
  return [...new Set(names)].join(" AND ");
}

// Older package.json files give an object, or a "licenses" array of objects.
function registryLicense(pkg) {
  const name = (l) => (typeof l === "string" ? l : (l && (l.type || l.name)) || "");
  const found = [pkg.license, ...(Array.isArray(pkg.licenses) ? pkg.licenses : [])].map(name).filter(Boolean);
  if (found.length < 2) return found[0] || "";
  const list = [...new Set(found.flatMap((l) => l.replace(/^\(|\)$/g, "").split(" OR ")))];
  return list.length > 1 ? `(${list.join(" OR ")})` : list[0];
}

// Fill in missing licenses, 20 lookups at a time; returns how many came from where.
async function fillLicenses(rows) {
  const queue = rows.filter((r) => !r.license);
  const from = { registry: 0, hand: 0 };
  async function worker() {
    for (let row = queue.shift(); row; row = queue.shift()) {
      if (row.npm) {
        const url = `https://registry.npmjs.org/${row.name.replace("/", "%2f")}/${encodeURIComponent(row.version)}`;
        const res = await fetch(url);
        if (res.ok) row.license = registryLicense(await res.json());
        else if (res.status !== 404) throw new Error(`npm registry ${res.status} for ${row.name}@${row.version}`);
      }
      if (row.license) from.registry++;
      else if ((row.license = READ_BY_HAND[`${row.name}@${row.version}`] || "")) from.hand++;
    }
  }
  await Promise.all(Array.from({ length: 20 }, worker));
  return from;
}

// Markdown table cell: escape backslashes first, then pipes, and keep it on one line.
const cell = (s) =>
  String(s || "")
    .replace(/\\/g, "\\\\")
    .replace(/\|/g, "\\|")
    .replace(/[\r\n]+/g, " ");

async function main() {
  const o = args(process.argv.slice(2));
  const sections = [];
  const summary = [];
  for (const repo of REPOS) {
    const tag = o.tags[repo] || `v${o.version}`;
    const { sbom, missing } = await loadSbom(repo, tag, o.sbomDir, o.sboms[repo]);
    if (!sbom) {
      summary.push(`| ${repo} | ${tag} | none | ${missing || "no SBOM supplied"} |`);
      continue;
    }
    const comps = (sbom.components || []).filter(
      (c) => (c.type !== "application" || c.name !== "cdxgen") && !isOwn(c),
    );
    const rows = comps
      .map((c) => ({ name: c.group ? `${c.group}/${c.name}` : c.name, version: c.version || "", license: licenseOf(c), npm: String(c.purl || "").startsWith("pkg:npm/") }))
      .sort((a, b) => a.name.localeCompare(b.name));
    const from = await fillLicenses(rows);
    const unknown = rows.filter((r) => !r.license).length;
    const inSbom = rows.length - unknown - from.registry - from.hand;
    const sources = [
      inSbom && `${inSbom} from the SBOM`,
      from.registry && `${from.registry} from the npm registry`,
      from.hand && `${from.hand} read from the package itself`,
      unknown && `${unknown} not recorded`,
    ].filter(Boolean);
    summary.push(`| ${repo} | ${tag} | ${rows.length} | ${sources.join(", ")} |`);
    const counts = {};
    rows.forEach((r) => (counts[r.license || "not recorded"] = (counts[r.license || "not recorded"] || 0) + 1));
    const byLicense = Object.entries(counts)
      .sort((a, b) => b[1] - a[1])
      .map(([l, n]) => `| ${cell(l)} | ${n} |`)
      .join("\n");
    const list = rows.map((r) => `| ${cell(r.name)} | ${cell(r.version)} | ${cell(r.license || "not recorded")} |`).join("\n");
    sections.push(
      `## ${repo} (${tag})\n\n| License | Components |\n| --- | --- |\n${byLicense}\n\n| Component | Version | License |\n| --- | --- | --- |\n${list}\n`,
    );
  }
  const md = `# HAX ${o.version}: third-party components

Generated by \`scripts/build-release-notices.mjs\` from each repository's release SBOM (CycloneDX). A license the SBOM leaves out comes from the npm registry, or from the package itself where the registry has none. License texts ship with each component in the distributed packages. Dual-license elections and weak-copyleft notices are in each repository's notices file; see [NOTICES.md](../NOTICES.md).

| Repository | Release | Third-party components | Where the license comes from |
| --- | --- | --- | --- |
${summary.join("\n")}

${sections.join("\n")}`;
  const out = o.out || join(ROOT, "procurement", "notices", `HAX-${o.version}-third-party.md`);
  mkdirSync(dirname(out), { recursive: true });
  writeFileSync(out, md);
  console.log(`wrote ${out}`);
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
