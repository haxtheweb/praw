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
 *
 * With --sbom-dir it reads <dir>/<repo>.json instead of downloading. A
 * GITHUB_TOKEN in the environment is used when set (public releases need none).
 * A repository whose release has no SBOM, or whose SBOM records no licenses,
 * is listed as such rather than skipped, so the notices never look more
 * complete than the SBOMs are.
 */
import { writeFileSync, readFileSync, existsSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const REPOS = ["webcomponents", "haxcms-nodejs", "haxcms-php", "create"];

function args(argv) {
  const out = { tags: {} };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--version") out.version = argv[++i];
    else if (a === "--sbom-dir") out.sbomDir = argv[++i];
    else if (a === "--tag") {
      const [repo, tag] = String(argv[++i]).split("=");
      out.tags[repo] = tag;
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

async function loadSbom(repo, tag, sbomDir) {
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
    const { sbom, missing } = await loadSbom(repo, tag, o.sbomDir);
    if (!sbom) {
      summary.push(`| ${repo} | ${tag} | none | ${missing || "no SBOM supplied"} |`);
      continue;
    }
    const comps = (sbom.components || []).filter((c) => c.type !== "application" || c.name !== "cdxgen");
    const rows = comps
      .map((c) => ({ name: c.group ? `${c.group}/${c.name}` : c.name, version: c.version || "", license: licenseOf(c) }))
      .sort((a, b) => a.name.localeCompare(b.name));
    const known = rows.filter((r) => r.license).length;
    summary.push(
      `| ${repo} | ${tag} | ${rows.length} | ${known === rows.length ? "every component has a license" : known === 0 ? "the SBOM records no licenses" : `${rows.length - known} components without a recorded license`} |`,
    );
    const counts = {};
    rows.forEach((r) => (counts[r.license || "not recorded"] = (counts[r.license || "not recorded"] || 0) + 1));
    const byLicense = Object.entries(counts)
      .sort((a, b) => b[1] - a[1])
      .map(([l, n]) => `| ${cell(l)} | ${n} |`)
      .join("\n");
    const list = known
      ? rows.map((r) => `| ${cell(r.name)} | ${cell(r.version)} | ${cell(r.license || "not recorded")} |`).join("\n")
      : "";
    sections.push(
      `## ${repo} (${tag})\n\n| License | Components |\n| --- | --- |\n${byLicense}\n` +
        (list ? `\n| Component | Version | License |\n| --- | --- | --- |\n${list}\n` : "\nThis SBOM records component names and versions but no licenses, so no per-component list is given.\n"),
    );
  }
  const md = `# HAX ${o.version}: third-party components

Generated by \`scripts/build-release-notices.mjs\` from the CycloneDX SBOM attached to each repository's GitHub release. License texts ship with each component in the distributed packages. Dual-license elections and weak-copyleft notices are in each repository's notices file; see [NOTICES.md](../NOTICES.md).

| Repository | Release | Components | License data |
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
