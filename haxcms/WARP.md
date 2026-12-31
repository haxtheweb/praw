# HAXcms Site & Backend Rules

Scoped rules for HAXcms sites and backends (`haxcms-nodejs`, `haxcms-php`, and any HAXcms site checkout with `site.json`/`pages/`/`files/`). This file is read when editing haxcms-path files. Authoritative rule records (Rule IDs + Scope) live in `RULES.md`.

## Scoped rules (triggers — full text in RULES.md)
- **HAXcms Site Organization** (`ZVEm3yg7jTXBsXBOp3yPzy`) — docs in `docs/`, page order in `site.json` (JSON Outline Schema), files in `files/`, page HTML in `pages/`. Cover pillars, pedagogical ontology, AGENTS.md projects.
- **HAXcms Site Metadata** (`rHQ7lLRZmZlnFveLrWslUN`) — `metadata.site.name` must align with the site folder name; do not change it otherwise (it establishes basePath).
- **Reserved Routes** (`Q4D9hL9sFNORlMPt1z2ZEb`) — `x/` prefix is reserved (`x/displays/search`, `x/displays/tags`, `x/manifest`); do not create conflicting routes.
- **HAXcms Page Creation via CLI** (`tRwt1R0Bv54nuHgEfl8IWe`) — create pages via `hax site node:add` / `hax site site:items-import`, never by hand-editing `site.json` or creating page dirs manually. CLI owns page structure; agent owns page content.
- **HAX Site Scaffolding** (`hax-site-scaffold`) — create HAXcms sites with `hax site`, not manually.
- **HAXcms Theme Build** (`cfypZRDQLaJ6XsXtEaveWT`) — after theme changes to `HAXCMSLitElement` subclasses, run `yarn run build`; never hand-edit `custom-elements.json`.
- **HAXcms Site Custom Code — Build On HAXCMSLitElementTheme** (`Z61LdOQ98DTTLRwen7tL9T`) — `custom/` themes extend `HAXCMSLitElementTheme`; custom code takes `html`/`css`/`svg`, `store` and `autorun`/`toJS` from `@haxtheweb/haxcms-elements/lib/core/HAXCMSLitElementTheme.js`, never bare `lit`/`mobx` (the import map only maps `@haxtheweb/` for `custom/build/`).
- **HAXcms Themes Reuse Core Elements, Restyled** (`cbad7cc2f7a14cabaf4d78`) — build theme chrome from `site-title`, `site-menu`, `site-menu-button`, `site-breadcrumb`, `site-active-title`, `site-region` (and other `ui-components`), styled through their `--*` properties, `::part()` and slots; when the look needs markup core can't draw, draw it from core engines (`store.routerManifest`, `site-query`, `x/random`) instead of re-walking the manifest; hand-build only what core has no element for; missing hook → issue in haxtheweb/issues.
- **Playful Themes Still Meet WCAG 2.2 AA** (`4dbbac4e61b94f5ead165f`) — loud looks stay loud but add the mechanism: a labeled stop control for any motion over 5s (on for reduced motion, remembered; CSS-only without script), no flashing over 3/s, contrast tested per palette, decorative glyphs silent, counters read as a sentence, `rem` text in fixed boxes, axe-core clean on every look.
- **HAXcms Themes Work in Edit Mode on a Phone** (`c8d48812b1914c97b978f2`) — tray margin resets when the tray is collapsed and at ≤800px; one column on mobile with `minmax(0,1fr)` / `min-width:0`; `clamp()` + `overflow-wrap:anywhere` on display type; decoration never takes content space; skip link first; check edit mode at 360/412/1280px with no sideways scroll.
- **HAXcms Themes Make the Values They Draw Editable In Place** (`09500396469d416a096379`) — a value the theme draws itself (site title/description/icon/banner/logo, license, author name/image/email/social links, a page's title/description/icon/image/tags) is wrapped in `haxcms-in-place` with an allow-listed address (`site:title`, `page:description:<id>`, …) and `data-in-place-text` on the text, or comes from a core element that does it (`site-title`, `site-active-title`, `site-active-media-banner`); links are wrapped from outside; no theme-made edit buttons; invisible to visitors and in edit mode, where the editor refuses in-place saves; CI (`in-place-values`) fails a theme that draws one unwrapped.
- **HAXcms Backend Security/Parity** (`a8bf4a47-3d4f-4f8e-a356-a04db66ce1ab`) — any audit/security issue must be resolved in BOTH `haxcms-nodejs` and `haxcms-php` for parity.
- **Plugins Work on Both Backends** (`27308dab-6b83-4c78-a0e3-3749dff2609a`) — a plugin, and any engine capability it needs, ships for `haxcms-nodejs` and `haxcms-php` in the same round: linked PRs in `haxcms-plugins` and both backends. Only a plugin for one environment (HAXiam, Make) is exempt, and its manifest and README say so.
- **Outline Designer Changes Run the Fuzzer** (`0cf20bb0-0afa-4c6a-9100-e76f76a5cc1a`, scoped webcomponents) — `saveOutline` changes in either backend also run haxcms-nodejs `npm run fuzz:outline` (with `--base-url` for haxcms-php).
- **MFR Call Namespacing** (`82dc87fd-6bc1-4d20-9d68-5b077bb88b89`) — see full detail below.
- **UbD course design** (`a1b2c3d4-e5f6-4789-9abc-def012345678`) — designing a unit for understanding → use `hax-ubd-backward-design` skill family; unit scope or larger; map constructs to real HAX elements.
- **UDL audit** (`4ab69ab2-d295-4c01-a448-1ce1689c7366`) — reviewing site reach for all learners → use `hax-udl-audit` skill (UDL 3.0); bias toward Action & Expression gaps.
- **Learning-science design** (`fc4153f1-90f0-4d22-a023-fec8f492b408`) — profile learner proficiency with `hax-proficiency-scaffolding`, fade support as skill rises; use `hax-feedback-design`, `hax-practice-and-retrieval`, `hax-reflection-prompts`; audit with `hax-instructional-events-audit` / `hax-multimedia-principles-audit`.

## MFR Call Namespacing (full detail) — rule `82dc87fd…`
System-level calls (site imports, file-format conversions, operations not scoped to a single site) must use the MicroFrontendRegistry (MFR) `@system/` namespace, registered from the on-premises OpenAPI spec at `/system/api/v1` (see `app-hax-system-api-registry.js` and `system-spec.yaml`; server handlers live in `haxcms-nodejs/src/systemRoutes/v1`). Site-scoped calls (actions scoped to a specific site) must use the `@site/` namespace (handlers in `haxcms-nodejs/src/siteRoutes/v1`); the v0→v1 siteRoutes migration is complete and legacy v0 site endpoints are removed — all site-scoped work goes through `siteRoutes/v1`. We moved off the legacy `@haxcms/` MFR registrations (e.g. `@haxcms/wordpressToSite`, `@haxcms/htmlToSite`) because they resolved to external endpoints on `open-apis.hax.cloud`, which have been phased out in favor of on-premises calls. Do not add new `@haxcms/`-namespaced registrations or wire new import/conversion flows through the retired `open-apis` broker (the legacy v0 import path); route new work through the v1 `@system/` (system-wide) or `@site/` (site-scoped) namespaces instead. The `create` CLI's `--import-structure` is a supported entry point, because `IMPORT_STRUCTURE_MAP` calls the v1 `site/import/:platform` dispatcher in-process. So a new importer ships in four places, each with its own PR opened without being asked: both backends, the webcomponents client, and the CLI (map entry, `--import-structure` help in `src/create.js`, `src/docs/hax.1`, README, and the `site-imports` test). The `hax-importer-dev` skill has the checklist. All API calls must originate on-premises (do not route through open-api.hax.cloud).

## Site architecture
- `docs/` documentation · `files/` static assets · `pages/` page HTML · `site.json` structure (JSON Outline Schema) · `manifest.json` PWA manifest.
- `metadata.site.name` aligns with folder name; `metadata.theme` holds theme config; `items` is the page hierarchy.
- Use HAXcms theme inheritance (`HAXCMSLitElement`); apply DDD tokens; ensure responsive + skip-link + site-menu/breadcrumb wiring.

## Content creation
- Use HAX-capable web components for rich content; apply DDD attributes for spacing/typography; include engaging/interactive elements; ensure content is editable via the HAX editor.
- Apply OER Schema metadata where applicable; support pedagogical objectives.
- Store media in `files/`; include alt text/captions; prefer `media-playlist` + `audio-player` for media presentation and direct audio playback.

## Workflow
- Edit content through the HAX editor when possible; keep JSON Outline Schema compliance; kebab-case slugs.
- `yarn run build` after theme modifications; never hand-edit generated manifests.
- Do not work with `v1/` assets in app-hax / sites dashboard (not used).
- Use the local `hax` CLI checkout, not `npx`; use `--y`/`--no-i`/`--auto` to avoid interactive prompts when running uninterrupted.

## Integration
- Follow HAXcms API conventions; proper error handling; maintain API versioning.
- For audit/security issues, verify + resolve in BOTH backends (see rule `a8bf4a47…`).
- Repurpose core code for loading data-model aspects rather than writing new abstractions; prefer reusing existing methods for file-path resolution and similar tasks.
- Any modification to site-spec or system-spec in one system must be mirrored in both systems.

## Site quality
Performance (lazy loading, caching, minimal deps) · Accessibility (heading hierarchy, skip links, screen-reader/keyboard, contrast) · SEO (meta descriptions, semantic structure, structured data, sitemap).

- **Platform upgrades** (`54e36477…`): never from the web process. Status only informs; upgrades run from a shell (`php scripts/platform-upgrade.php`, or `hax platform upgrade`), driven by the release manifest, never touching site data, and never on HAXiam (`haxiam-managed`) deployments. Full text in RULES.md.
- **HAXiam**: check the `config->iam` path in endpoint/auth changes; enforce user/path alignment; verify in both backends (rule `1286150d…`).

---
*Scoped to haxcms. Full rule registry + IDs: `RULES.md`. Always-on global rules apply in addition.*
