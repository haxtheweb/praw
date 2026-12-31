# HAX Ecosystem AI Agent Rules

This document is the single source of truth for HAX ecosystem AI agent rules, whichever agent harness loads them. Each rule carries a `Scope:` field that determines how it is delivered as agent context.

## Scope System

Every rule has one of four scopes:
- `global` — universal rules, always-on as Global Rules regardless of working directory. Keep this set small (critical, cross-cutting rules only).
- `webcomponents` — rules that apply only when developing HAX web components. Authoritative copy lives in `webcomponents/WARP.md`; this registry entry is the record.
- `haxcms` — rules that apply only when working on HAXcms sites/backends. Authoritative copy lives in `haxcms/WARP.md`.
- `design-system` — rules that apply only when working on the DDD/SimpleColors design system. Authoritative copy lives in `design-system/WARP.md`.

`scripts/build-rules.js` parses this file, emits `exports/rules-global.json` (the minimal always-on set to sync into an agent's global rules, such as Warp's Global Rules), `exports/rules-by-scope.json` (per-scope groups for regenerating the subdirectory `WARP.md` files), and reports duplicate Rule IDs / duplicate content. `bash scripts/manage-rules.sh validate` runs the same checks.

## Rule Precedence System

**CRITICAL**: Rules are listed in **ASCENDING ORDER OF PRECEDENCE**
- Rules that appear **LATER** in the list take precedence over rules that appear **EARLIER**
- Project-specific rules (with file paths) take precedence over personal rules
- Subdirectory rules override parent directory rules
- When conflicts exist, **ALWAYS** follow the rule that appears **LAST**

### Precedence Hierarchy
1. **Personal Rules** (lowest precedence)
2. **Ecosystem-wide Rules**
3. **Project Rules** (higher precedence)
4. **Subdirectory Rules** (highest precedence)

## 🏗️ Architecture & File Structure Rules

### HAXcms Site Organization
- **Rule ID**: `ZVEm3yg7jTXBsXBOp3yPzy`
- **Scope**: `haxcms`
- **Content**: For the HAXcms site, all documentation is located in the `docs` folder. The site structure includes `site.json` for page order in JSON outline schema format, all files are under the `files` folder, and all page HTML content is in the `pages` folder. Documentation should ensure coverage of pillars, pedagogical ontology, and relevant projects referenced in AGENTS.md to maintain comprehensive ecosystem context.

### HAXcms Site Metadata
- **Rule ID**: `rHQ7lLRZmZlnFveLrWslUN`
- **Scope**: `haxcms`
- **Content**: In a site.json / hax site the metadata.site.name property is used to help establish the correct basePath in some scenarios. This value should not be modified to be anything other than put into alignment with the name of the folder the site is named.

### Reserved Routes
- **Rule ID**: `Q4D9hL9sFNORlMPt1z2ZEb`
- **Scope**: `haxcms`
- **Content**: The `x/` prefix for routes is reserved for internal HAXcms paths such as `x/displays/search` and `x/displays/tags`.

### Web Component Registry
- **Rule ID**: `69qEidWQwmAfq9eWziwMLn`
- **Scope**: `webcomponents`
- **Content**: wc-registry.json is a file that is built by the ubiquity script and is used for our "magic script". This register contains references to every valid web component that we publish on our CDN and is hydrated based on tag-name being undefined, detected in the DOM, and then imported dynamically at the associated object key.

### Issue Tracking
- **Rule ID**: `tJnuFVxe11BgToleU8oPxK`
- **Scope**: `global`
- **Content**: For any git repository in the HAX ecosystem, check issues against the unified issue queue at https://github.com/haxtheweb/issues (for example `gh issue list --repo haxtheweb/issues`).

### HAXcms Backend Security/Parity
- **Rule ID**: `a8bf4a47-3d4f-4f8e-a356-a04db66ce1ab`
- **Scope**: `haxcms`
- **Content**: Anytime an audit or security issue is raised for either `haxcms-nodejs` or `haxcms-php`, verify and resolve it in both backends to maintain feature parity and security consistency.

### Plugins Work on Both Backends
- **Rule ID**: `27308dab-6b83-4c78-a0e3-3749dff2609a`
- **Scope**: `haxcms`
- **Content**: A HAXcms plugin, and anything the plugin engine gains for one (a `ctx` helper, a hook, a contract, a settings field), is built for both `haxcms-nodejs` and `haxcms-php` in the same round, with the same behavior and the same cases. The only exception is a plugin that can work in one environment and nowhere else, such as one for HAXiam or for Make (`haxcms-browser`); its manifest says so (`runtimes`, `targets`) and its README says why. The work is finished when three pull requests exist and link to each other: `haxcms-plugins` (spec, reference engine, plugin and cases) and one in each backend with the engine code and the spec copy. Each backend's plugin run (`test/plugins/run-all.mjs`) fails when the spec has a case its adapter can't set up, so a backend that is behind is a red check and not a silent skip.

### MFR Call Namespacing (`@system/` and `@site/`)
- **Rule ID**: `82dc87fd-6bc1-4d20-9d68-5b077bb88b89`
- **Scope**: `haxcms`
- **Content**: System-level calls (site imports, file format conversions, operations not scoped to a single site) must use the MicroFrontendRegistry (MFR) `@system/` namespace, registered from the on-premises OpenAPI spec at `/system/api/v1` (see `app-hax-system-api-registry.js` and `system-spec.yaml`; handlers in `haxcms-nodejs/src/systemRoutes/v1`). Site-scoped calls must use the `@site/` namespace (handlers in `haxcms-nodejs/src/siteRoutes/v1`); v0 site endpoints are removed. Do not add new `@haxcms/`-namespaced registrations or route new work through the retired `open-apis` broker (the legacy v0 import path) — use `@system/` or `@site/` instead. A new site importer is complete only when every layer is wired and each repo has its PR open without being asked: both backends (`haxcms-nodejs` and `haxcms-php`, same behavior), the webcomponents client (MFR service and chooser card), and the `create` CLI, where `IMPORT_STRUCTURE_MAP` must map `<name>ToSite` to the `site/import/:platform` dispatcher (which calls the v1 handlers in-process) and the name must be listed in `--import-structure` help, the man page and the README. Use the `hax-importer-dev` skill. (Full detail lives in `haxcms/WARP.md`.)

### Editor State vs Site State (Dual Store)
- **Rule ID**: `d513754d87c145d6a166ec`
- **Scope**: `webcomponents`
- **Content**: Keep the two MobX stores separate. `HAXStore` (`hax-body/lib/hax-store.js`) owns editor state (active node, edit mode, gizmo, preferences, tour); `haxcms-site-store` (`haxcms-elements/lib/core/haxcms-site-store.js`) owns site/CMS state (manifest, active page/route, site metadata, theme configuration). `haxcms-site-editor-ui` is the only bridge between them and runs the save flow (editor content, then backend API, then manifest update). HAXStore must never know about CMS routing, and the site store must never manipulate page DOM content. Rationale and flow: KNOWLEDGE.md entry "Dual-store architecture".

### HAXiam Multi-Tenant Path/User Alignment
- **Rule ID**: `1286150dc8944178aa82ca`
- **Scope**: `haxcms`
- **Content**: When changing API endpoints or auth code in haxcms-php or haxcms-nodejs, check the HAXiam path (`config->iam`) as well as single-tenant mode. In multi-tenant mode each user has an isolated sites directory, and endpoints such as `connectionSettings` must enforce strict alignment between the authenticated user and the requested path (for example `getIAMTenantUserName()` and `getRequestPathUserName()`). Never weaken that check, and verify the change in both backends. Rationale: KNOWLEDGE.md entry "HAXiam multi-tenant auth model".

### HAXcms Platform Upgrades Run From a Shell, Never on HAXiam
- **Rule ID**: `54e36477-ac8a-4fb2-bd9e-c46463f608aa`
- **Scope**: `haxcms`
- **Content**: HAXcms never updates itself from the web process. The admin panel's Status page and the system status report only say that a release or a missing security fix exists (security status comes from the published advisories on haxtheweb/issues, matched by each backend's package name and patched version) and show the steps for the detected install method; they never download, unpack or write release files, and no endpoint may be added that does. Upgrades run from a shell as the user who owns the files: `php scripts/platform-upgrade.php upgrade|verify|rollback` for haxcms-php installs, which `hax platform upgrade|verify|rollback` runs for you; npm, Docker and git installs are updated with the tool they came from. The upgrader is driven by the release manifest (`platform-manifest.json`): it writes only manifest-listed code paths after checking the archive against `SHA256SUMS` and every file against the manifest, backs up what it changes, never touches `_config`, `_sites`, `_published` or `_archived`, and rolls back on a failed check. On a HAXiam (`haxiam-managed`) deployment the host manages HAXcms: no update checks run, and `upgrade`, `verify` and `rollback` refuse in both the PHP script and the CLI. Keep these invariants in any change to the status report, the upgrader, the CLI or the release workflow (haxtheweb/issues#1768).

### Canonical Repository Directories Are Never Renamed
- **Rule ID**: `7e2c1a94-3b58-4d0f-9c6a-1f8e4d2b5a30`
- **Scope**: `global`
- **Content**: Never rename, move, or delete the canonical repository folders in the local HAX ecosystem working directory (the folder that holds all HAX repo checkouts — for example `create`, `webcomponents`, `haxcms-nodejs`, `haxcms-php`, `praw`, `docs`, `issues`). These folders are the single source of truth for local work; renaming a canonical folder (e.g. to a hidden `.name-<suffix>` copy) makes the work it contains effectively lost. If a repo must be duplicated for isolation (parallel agents, test fixtures), work in a hidden dot-suffixed copy (e.g. `.create-t0D9Xyd1`) and leave the canonical folder in place. When the work is finished, restore relocated checkouts to their canonical names. If a canonical folder is missing or gutted (only `node_modules` / lockfiles remain), recover it from the newest clean git checkout (including hidden copies and `.backup_*` folders) and put it back under its canonical name before doing further work there.

### Schema Repos — Documentation-Only Contracts
- **Rule ID**: `9f3c2a7e-6b1d-4e8a-9c5f-2d7b8e1a4f60`
- **Scope**: `global`
- **Content**: Five repos document HAX's core contracts/data-shapes; each is documentation-only (no runtime code) — the consuming runtime lives in `webcomponents`. Read the relevant one before authoring against, or asking an agent to reason about, that contract: `json-outline-schema` (`site.json`'s outline structure: `items` with `id`/`parent`/`order`/`indent`/`location`/`slug`, plus the Skeleton API for starter-site templates; consumed by both HAXcms backends and `haxcms-site-store`); `hax-schema` (`haxProperties`/HAXSchema — the contract that makes a web component HAX-capable: gizmo metadata, `settings` form fields, `haxHooks` lifecycle integration, `demoSchema`); `hax-element-schema` (`HAXElementSchema`, the lightweight `{tag, properties, content, eventName}` virtual-DOM object HAX uses for insertion, duplication, and DOM↔schema conversion via `haxElementToNode`/`nodeToHaxElement`; companion to `hax-schema`, since `demoSchema` entries are `HAXElementSchema` objects); `merlin-schema` (the Option/Program contract for Merlin, the universal command palette and voice assistant implemented by `<super-daemon>`, opened with `Alt+Shift` and shared across HAXcms, the HAX body editor, and app-hax); `appstore-spec` (the schema for HAX's media/app browser — external media provider definitions in `apps`, reusable content stacks in `stax`, and preloaded custom elements in `autoloader`, backing `generateAppStore`-style endpoints that feed the HAX editor's media tray).

## 🎨 Design System Standards

### DDD Design System (Primary)
- **Rule ID**: `MLhl56jNSqHvnRiAW5A2GR`
- **Scope**: `design-system`
- **Content**: The design system called DDD is located under the path `elements/d-d-d` and should be leveraged for fonts, colors, padding, spacing, margins and other consistency in component and site design.

### DDD Usage Audit
- **Rule ID**: `MT6HPJ9BDhA13jwSXjcmeA`
- **Scope**: `webcomponents`
- **Content**: Whenever working on a specific webcomponent, perform a quick audit to ensure proper usage of the DDD design system. (Design-system detail lives in `design-system/WARP.md`.)

### SimpleColors (Legacy System)
- **Rule ID**: `K0lV6BJOPrqP7iJMZkemUw`
- **Scope**: `design-system`
- **Content**: We have an older color based designs system called SimpleColors. We still use this in order to fill in gaps in DDD as far as shades of all colors. SimpleColors creates a base line color spectrum for levels of red, orange, blue, etc. When possible we should be using DDD's colors instead of these, though there are elements that will still leverage it in unique situations.

### DESIGN.md Compliance (PRAW Design Source of Truth)
- **Rule ID**: `c4f0b69d-9ed4-4b6d-bf52-6a3d9937c98f`
- **Scope**: `design-system`
- **Content**: For any design-related decisions in this repository, `DESIGN.md` at the repository root is the canonical source of truth. Future design work must conform to its design tokens, CSS variable implementation patterns, component guidance, and Do's/Don'ts.

### DDD Palettes vs Single Colors
- **Rule ID**: `447f8d9bc5484749b1188e`
- **Scope**: `design-system`
- **Content**: Use `data-primary` / `data-accent` for a single color on an element (they set `--ddd-theme-primary` / `--ddd-theme-accent`); use `data-palette` for a coordinated multi-color palette across a region or site (`--ddd-palette-color-1` to `-7`, palettes `0` to `7`). `DDDPaletteStyles` selects `[data-palette="N"]`, not `:host([data-palette])`, so those styles must exist where they can match the element: extend `DDDSuper(...)` so DDD registers at the document level, or add `DDDAllStyles` to the global theme stylesheet via `HAXCMSGlobalStyleSheetContent()`. Shadow-scoped inclusion alone can make palette switching silently do nothing. Details: KNOWLEDGE.md entry "DDD data-palette".

### HAX UI: Admin Surfaces Layer of DDD
- **Rule ID**: `1992902d74844c908ab446`
- **Scope**: `design-system`
- **Content**: Admin surfaces (anything only a signed-in editor sees whose job is to change settings or data: site admin and its sections, outline-designer, revisions, reports, system admin, and editor chrome as it is updated) use HAX UI, the admin layer of DDD, not DDD's content scale. Spread `HaxUiAdminTokens` and `HaxUiAdminPrimitives` from `@haxtheweb/hax-body/lib/hax-ui-styles.js` and style with `--hax-ui-*` only (14px text, 32px rows, one accent; every value maps to a DDD primitive). Site and system admin sections render inside the one admin dialog and never draw their own titlebar or Save button: the shell's action bar stages saves, lights Save when there are changes and asks before leaving with unsaved changes. Authored content, themes and anything a visitor sees stay on DDD. Missing values go into `HaxUiAdminTokens` (mapped to DDD) before use; proposed tokens are documentation until adopted. Guide: `elements/d-d-d/design-system/source/hax-ui-admin.md` in haxtheweb/webcomponents; audit with `hax-pattern-library-audit` (`contract-admin-*`). outline-designer is the reference implementation.

### HAXcms Prototypes Are Built On The Real System
- **Rule ID**: `ccca6768-05e0-4d4d-b3a1-4b9895531558`
- **Scope**: `design-system`
- **Content**: A prototype of HAXcms itself (whole-site designs, the editor top bar and edit mode, menus, outline, site or system admin, the dashboard, and any multipage flow) is built on the running system from latest main, never redrawn from memory. Use the `haxcms-prototype` skill (<https://github.com/haxtheweb/praw/tree/main/skills/haxcms-prototype>). Write the prototype brief first: the real states shown, in order, and exactly what is proposed in each. The base of every state is either a branch of the real code or an unchanged capture from the haxcms-nodejs UI inventory (`npm run ui:inventory`); only the proposed change is authored by hand, and it is always visibly marked as proposed. Visible text outside proposed regions must be real labels; new labels, components and tokens are declared in the brief. Styles come from the inventory's `tokens.css` (HAX UI for admin surfaces and editor chrome, DDD for anything a visitor sees, per `1992902d74844c908ab446`), never retyped values. Multipage and admin flows show each step as its own real state. Every prototype carries its provenance (commit SHAs, inventory date, fixture) and passes the skill's fidelity check before review. When review finds drift, fix the prototype and record the cause: an inventory gap is fixed in `scripts/ui-inventory.js`, a repeatable agent mistake goes in the skill's deviation log. A loose concept sketch is allowed only when asked for, labeled "Concept, not the current UI", and is never reviewed as a HAXcms prototype. Single elements use `hax-element-demo`. Tracked in haxtheweb/issues#3234.


### Admin Fields Are simple-fields
- **Rule ID**: `956c54783626475ea901a6`
- **Scope**: `design-system`
- **Content**: Every field in admin chrome (app-hax, HAXcms core UI, the editor, outline-designer, the character builder) is a `simple-fields-field`: text, search, select, textarea, checkbox and radio. Style it with `HaxUiAdminSimpleFields` from `@haxtheweb/d-d-d/lib/HaxUiAdminControls.js` (`class="hax-ui-simple-field"`, `compact` for a 32px toolbar field) and read changes from `value-changed` (`e.detail.value`; it also fires for the value it was rendered with, so set state from it rather than toggling). Never hand-draw `<input>`, `<select>` or `<textarea>` in admin chrome: a native control styled per element is how white-on-white dark mode bugs slip through, and one element gives one look, one keyboard and screen reader behavior and one place where light and dark colors are set. Hidden and file inputs are not fields. Enforced in haxtheweb/webcomponents by the HAX UI admin contract check (`yarn lint:hax-ui-admin`, rule `raw-field`), which fails `yarn precheck` and CI on a new hand-drawn field; fields that predate the rule are listed in `scripts/hax-ui-admin-contract.baseline.json` and are converted when their files are touched. Extends `1992902d74844c908ab446`.


### Every Area Has an Icon, a DDD Color and a Motion on Record
- **Rule ID**: `411423ec-d922-4bd4-8c45-3d8c65b9fbfa`
- **Scope**: `design-system`
- **Content**: Every part of HAX that people are shown (a project area, backend, tool, schema, surface or site in the network) has one icon, one DDD color and one icon motion, and all three are on record in PRAW before it ships: the `%%@ node <id> icon=<set:name> color=<DDD color name> motion=<DDD motion name>` line in the ecosystem web that draws it (`ecosystem/web/hax-ecosystem.mmd` for an area, that area's sub-web for a part of it) and, for a site, its entry in `ecosystem/network.json`. That record is the only copy: anything that shows an area (a site, the network bar, a dashboard or Merlin entry, docs, social art, a poster) takes the icon, color and motion from it and never picks its own, and a change is made to the record first. The icon is in `@haxtheweb/simple-icon` or `@haxtheweb/hax-iconset`, drawn in one ink on the 24 grid, and is HAX's own mark: never another project's logo, mascot or wordmark. The color is a DDD named color with a black or white glyph, whichever contrasts more. The motion is one of the nine DDD icon motions (`pop`, `wiggle`, `tilt`, `beat`, `lift`, `spin`, `nudge`, `strike`, `glow`; the scale motion is `beat`, `pulse` is the attention ring), which plays once on hover or keyboard focus, never moves under `prefers-reduced-motion: reduce` and never carries meaning alone. Style guide, when to use each motion and how to add one: `ecosystem/README.md`, "Area icons, colors and motion" (<https://github.com/haxtheweb/praw/blob/main/ecosystem/README.md#area-icons-colors-and-motion>).

### Status Indicators Use the DDD Indicator Contract
- **Rule ID**: `336aa15d-fa60-4313-9dad-414f97ba383b`
- **Scope**: `design-system`
- **Content**: Any badge that says how a thing is doing (a page or content check, a connection or service starting, running or offline, a person's presence, an unread or findings count) is the DDD indicator: `renderDDDIndicator()` with `DDDIndicatorTokens` and `DDDIndicatorStyles` from `@haxtheweb/d-d-d/lib/DDDIndicator.js`, never a coloured dot or pill an element draws itself. The icon is the thing and never changes; the badge sits in its corner. Top right is the status of the thing and counts (`fix` circle with !, `check` triangle with !, `clear` circle with a check, `working` arc, `count` 1-9 then 9+); bottom right is a person or a connection, where chat apps put presence, so an avatar can carry both (`online` dot, `busy` bar, `off` hollow ring, `offline` ring with a slash). Every state has its own shape and glyph and whatever shows the badge says the state in words (accessible name, tooltip), so colour is never the only signal. Colours are `--ddd-indicator-*` light-dark pairs taken from the DDD palette that follow the surface behind the badge, not the page: dark chrome sets `color-scheme: dark` and gets the dark fills. Every fill clears 3:1 on its surface and every glyph 4.5:1 on its fill (why light warning is Roar golden with Potential midnight on it, and dark error is Discovery coral). The badge is cut out of the icon by a 2px ring in the surface colour: whatever draws it sets `--ddd-indicator-ring` to its own background. Indicators are separate from `--ddd-status-*`, which say whether an answer is right; never reuse one for the other. When a status gets worse the badge beats once (DDD motion `beat`); getting better is quiet, and nothing moves under reduced motion. Exported in the DTCG tokens as the `indicator` family. First consumers: the HAX editor's page check (haxtheweb/issues#3437) and, to adopt, browser.hax.cloud's starting/running light (`working` while starting, `online` when running). See "Status indicators" in `design-system/WARP.md`.

### Cards in a List Share One Shape
- **Rule ID**: `689945df-af91-4b1c-8b8e-915c00e8f5b1`
- **Scope**: `design-system`
- **Content**: Cards shown side by side in a list, row, grid or carousel (site cards on the workbench, Kit and theme cards, element and search results, dashboard tiles) are one shape: the same width and the same height, whatever each card has to say. A card with a one-line title, fewer status lines or no image keeps its neighbors' height; it never shrinks to its content. Build it so the list sets the height rather than each card: the list item stretches (`align-items: stretch` in a flex row, the default in a grid), the card's host is a flex column that fills it (`display: flex; flex-direction: column` plus `flex: 1 1 auto` down to the content area), and whatever sits at the bottom of the card (status lines, actions, a footer) is pushed there with `margin-top: auto` so it lines up across the row. Images keep a fixed aspect ratio with a same-size placeholder when there is none, titles clamp to a set number of lines, and optional details never add a row to only some cards: they go behind a disclosure, into a tooltip or into a line every card has. A card on its own (not in a list) can size to its content. Applies to admin surfaces (`1992902d74844c908ab446`) and to anything a visitor sees. First fixed in app-hax's workbench site cards (`app-hax-site-bar` in `app-hax-search-results`).

## 🧩 Web Component Development

### HAX Schema Capability
- **Rule ID**: `rVsCTSDjae8lRmsJmPO3Mk`
- **Scope**: `webcomponents`
- **Content**: Elements with a haxProperties method are HAX capable, leveraging the HAXSchema standard to interface with the HAX editor. The demoSchema part provides all necessary information to create example elements in HAX. For demos launching in codepen, use demoSchema and HAX helper methods to create valid demos with appropriate tag names, properties, and slotted content for accurate examples.

### Accessibility Audits
- **Rule ID**: `7CPveFErpSF0aZ8tKqxw0Y`
- **Scope**: `webcomponents`
- **Content**: Whenever working on a specific webcomponent, perform a quick audit for potential accessibility enhancements without assuming issues exist, but ensure to look for them.

### Color Vision — Opposing Actions Read Apart Without Color
- **Rule ID**: `13a03330-483e-404e-9e48-b0d9f16432d3`
- **Scope**: `webcomponents`
- **Content**: Any pair of controls or states a person must tell apart (accept vs dismiss, save vs cancel, keep vs delete, on vs off, pressed vs not pressed) must stay distinguishable in greyscale (low-power and night modes, personal preference) and with red/green or blue/yellow color vision deficiencies. Hue alone never carries the difference: either the two fills differ by at least 3:1 in luminance, or a non-color cue does the work. Use the HAX UI conventions: fill weight shows which action is primary (filled, then outlined, then text); the diagonal hatch (`--hax-ui-danger-hatch`, `--hax-ui-danger-hatch-on-fill`) shows that an action throws work away; pressed and on states add a bar, border or knob position, not only a wash. When you add or change such a pair, declare it in `scripts/vision-pairs.json` in haxtheweb/webcomponents (with `evidence` for any non-color cue, so removing the cue later fails the check) and run `yarn lint:vision`; `yarn precheck` runs it blocking. Judge what the math can't see (icons, patterns, layout) with `yarn vision:gallery <url> --selector <css>`, or DevTools > Rendering > Emulate vision deficiencies. HAX's correct/incorrect convention (purple vs green, not red vs green) follows from the same rule. Tracking: <https://github.com/haxtheweb/issues/issues/3219>.

### Meaning Channels — Meaning and Consequential Decisions Use All Five
- **Rule ID**: `8d0c033b-7c96-4c6e-aafc-7dfff8ad9123`
- **Scope**: `webcomponents`
- **Content**: Anything that carries meaning a user must interpret, or a decision with consequences (saving permanently, deleting permanently, confirm vs deny, correct vs incorrect), conveys it through all five channels: (1) a label shown on hover and on focus; (2) a color different enough to tell apart (HAX uses green for correct and purple for incorrect, not red); (3) a focus state; (4) a texture or pattern that still distinguishes it in grayscale; (5) an icon unique to that meaning. Applies to: quiz feedback, confirm/deny and accept/cancel actions, form validation, status chips (draft/published/locked), outline states (new/deleting/current page), revision diffs, chart series and learner progress, reading flags and highlights. Easily undone edits (e.g. turning a paragraph into a heading) and purely navigational or aesthetic controls only need a clear label, a focus state and contrast. Does not need texture: ordinary toolbar buttons, navigation links and menus, tabs and toggles (a selected state still needs more than color). This extends the Color Vision rule (`13a03330-483e-404e-9e48-b0d9f16432d3`), whose danger hatch and `yarn lint:vision` pairs cover the color and texture channels. Enforcement: checked in review, and by the accessibility checks where automatable. Tracking: <https://github.com/haxtheweb/issues/issues/3262>.

### Status Roles — One Meaning per Color and per Line Style
- **Rule ID**: `2661bdda-faa0-4c95-9a21-1bb8733966c1`
- **Scope**: `webcomponents`
- **Content**: A status color or line style means one thing everywhere in HAX, so a person never has to learn that a signal means something else on another screen. Color: red (`--hax-ui-danger`) is for destructive actions and errors only; green (`--hax-ui-success`, `--ddd-status-correct-*`) is correct, saved or done; purple (`--ddd-status-incorrect-*`, `--hax-ui-incorrect`) is incorrect or a mismatch and nothing else, so HAX has no purple "done", "merged" or "closed" state. A finished or ended state that is not a failure uses the success or `muted` tone, never danger or incorrect. GitHub uses purple for merged and closed work; where HAX shows GitHub issue or pull request state (PRAW, the component gallery, onboarding lenses), show it as an icon and word on a neutral pill, not in GitHub's colors. Line style, for answer and form states (`--ddd-status-*-line`): solid is plain or correct, dotted is incorrect, double is an answer the reveal action showed (drawn at `--ddd-status-revealed-width`, as a double line needs 3px), dashed is not available; texture for consequence in admin is the danger hatch. A new state takes a style no other meaning uses, or reuses one only when it means the same thing. This sits under the Meaning Channels rule (`8d0c033b-7c96-4c6e-aafc-7dfff8ad9123`), which says every meaning needs a color and a texture; this rule keeps each of those channels unambiguous. Enforcement: `elements/d-d-d/test/ddd-token-families.test.js` in haxtheweb/webcomponents fails when two status states share a line style, and review covers color use. Tracking: <https://github.com/haxtheweb/issues/issues/3219>.

### Dark Mode and Reduced Motion
- **Rule ID**: `34ef39a0-b970-43ba-b68a-251f99d64424`
- **Scope**: `webcomponents`
- **Content**: Every element responds to dark mode and respects reduced motion. Colors an element sets change in dark mode: take them from DDD tokens (which have dark values) or switch them with `light-dark()`, `prefers-color-scheme` or `color-scheme`; never hard-code colors that render the same in both schemes. With `prefers-reduced-motion: reduce`, no CSS animation, transition or `element.animate()` longer than 10ms runs on the element or in its shadow root, on load or on hover/focus. The webcomponents `dark-motion` check enforces this for every element a pull request changes; its baseline (`scripts/dark-motion.baseline.json`) only shrinks. Contrast in each scheme is the contrast check's job.

### JavaScript Standards — globalThis
- **Rule ID**: `CEHsAztyfB2vTCwtHGGnbk`
- **Scope**: `webcomponents`
- **Content**: When writing global scope referenced JavaScript, use `globalThis` instead of `window` for consistency.

### Shadow-Boundary ARIA References
- **Rule ID**: `410c4334-a186-4356-9584-0796e5d2bc2d`
- **Scope**: `webcomponents`
- **Content**: An `id` reference (`aria-labelledby`, `aria-describedby`, `aria-controls`, `aria-owns`, `aria-activedescendant`, `<label for>`) only resolves inside the tree it is written in. One that points from light DOM into a shadow root, or out of a shadow root to light DOM, finds nothing and fails silently: no error, no axe failure in many cases, just a control with no name. Inside an element, keep the labelling control and its label in the same shadow root, or take the label as a property/attribute and render it next to the control. To label a shadow-internal control from slotted or light DOM content, set the reflected element properties (`ariaLabelledByElements`, `ariaDescribedByElements`, `ariaControlsElements`) in `firstUpdated`/`updated`; they resolve outward only (shadow tree to light DOM or ancestor trees), never inward, so a host cannot be labelled by its own shadow content this way. They are Baseline Newly available, so feature-detect (`'ariaLabelledByElements' in Element.prototype`) and keep a working label when they are missing (see the Browser Support Policy rule `4e0800ef-32ff-42dc-83f0-bbb953d97554`). Focus: when the element wraps one internal focusable control that owns the semantics (an input, a button), attach the shadow root with `delegatesFocus: true` (in Lit, `static shadowRootOptions = { ...LitElement.shadowRootOptions, delegatesFocus: true }`) instead of putting `tabindex` on the host; do not also give the host a role or state, or focus lands on the inner control and the host's state is skipped. When the host itself is the control (a custom toggle with `role` and `aria-pressed` on the host), put `tabindex="0"` on the host and leave `delegatesFocus` off. Never use a positive `tabindex`. Check this when adding or reviewing labels, descriptions or focus handling in an element; `hax-a11y-audit` checks the authored-content side. Source: Modern Web Guidance `accessible-web-components`. Tracking: <https://github.com/haxtheweb/issues/issues/3298>.

### HAX Content Authoring
- **Rule ID**: `eis0l9w9l2jG1COFySmvdT`
- **Scope**: `webcomponents`
- **Content**: When you write content for hax sites make sure that the webcomponent tags you are using are things that could have been authored and put in the page. This means written using the HAX editor via elements that have HAXSchema. This registry has a list of all valid HAX capable elements and while not always used on every page, it's useful for knowing what is possible. Some times supplying visually interesting content helps with engagement for video, table, and block element data. Also keep in mind the DDD attributes that we support to help make headings and paragraph content offset in a consistent way.

### a11y-collapse heading-button
- **Rule ID**: `WQoGOB824VGW5HECMh08ew`
- **Scope**: `webcomponents`
- **Content**: When using a11y-collapse, ensure that the `heading-button` property is set on the HTML element to make it easier for the end user to click the whole heading to expand the content. Without it, only the small toggle icon is clickable; with it, the entire heading bar becomes a clickable button, which is a better UX.

### haxHooks lifecycle integration
- **Rule ID**: `haxhooks-lifecycle-integration`
- **Scope**: `webcomponents`
- **Content**: Elements that need to participate in HAX lifecycle / state changes without importing HAX implement a `haxHooks()` method mapping hook names to element method names. The platform stays type-agnostic by routing through these hooks rather than hard-coding support for specific elements or file types. Use `processFileUpload` (returns `{ fileUuid, operation, valueMapping, fallbackType? }` or `false`) to let an element own its post-upload conversion from the generic tray upload / drag-drop path (`HAXStore.applyFileUploadTransform`), mirroring the per-field schema `uploadTransform`. Use `gizmoRegistration` to extend `validGizmoTypes` or register an app store. Use `mediaSourceUpdated` to refresh an element's live preview when a backing file changes in place. Use `preProcessInsertContent` / `preProcessNodeToContent` / `postProcessNodeToContent` to hook insertion / export serialization. Use `activeElementChanged` / `editModeChanged` to sync edit state. Use `inlineContextMenu` to add context-menu buttons. The authoritative hook list and signatures live in the comment block at the top of `HAXWiring.js` (`elements/hax-body-behaviors/lib/HAXWiring.js`) and are mirrored in `hax-schema/README.md` under `# Hax hooks`.

### Works With or Without HAX
- **Rule ID**: `40983ddf-40b7-4a5e-a600-8f9fcb58da83`
- **Scope**: `webcomponents`
- **Content**: Content made with the HAX editor must work when HAX is not present. A HAX-capable element knows about HAX only through `static get haxProperties()` (and `haxHooks()` when needed), never by importing or requiring the editor. An element may react to editing only to block clicks while editing (buttons, dialog openers, links), to expose editable content that is hard to reach visually, or to extend the HAX UI through hooks, and it must still render and work outside HAX. Only elements built for a HAX site may depend on one (an in-page menu, `smart-collection-list` reading `site.json`). Elements that rely on a third-party service must still work without HAX. Rationale: KNOWLEDGE.md entry "With or without HAX, work".

### Educational Content Standards (OER Schema)
- **Rule ID**: `c3XjsqFbCmoA3cxsooNyxG`
- **Scope**: `webcomponents`
- **Content**: Creating educational elements in HAX? Apply OER Schema metadata for consistent semantic structure and interoperability. Audit authored content with the `oerschema-audit` skill; find components missing schema with the `oerschema-integration-finder` skill. Map to real OER classes (Course/Unit/Module/Lesson/LearningObjective/Assessment/Quiz/Activity/Task/Rubric/SupportingMaterial/TableOfContents) — never invent classes.

### User-Scaffold For Adaptive UX State
- **Rule ID**: `01ed665f326941e9888ab1`
- **Scope**: `webcomponents`
- **Content**: Adaptive and remembered user state goes through the `user-scaffold` singleton (`globalThis.UserScaffold.requestAvailability()`), not ad-hoc localStorage or per-component trackers. Settings a person chooses (preferences, seen-once flags, layouts) go through `@haxtheweb/utils/lib/user-preferences.js`, which keeps them in the user-scaffold profile (rule "Remembered Settings — One Registry, One Shape"); never write them into `ltMemory` yourself. Use `stMemory` for session-level behavior, and honor the `active` flag, which pauses tracking when it would conflict with other systems. Treat it as the foundation for system-level adaptive features (welcome messages, adaptive tutorials, save-failure recovery). Rationale: KNOWLEDGE.md entry "User-scaffold".

### Remembered Settings — One Registry, One Shape
- **Rule ID**: `ad11e31e-bccf-4569-b61c-c89e6635b6d2`
- **Scope**: `webcomponents`
- **Content**: Every setting HAX remembers for a person (a preference, a layout, a seen-once flag, a consent choice) is registered in `HAX_PREFERENCES` in `@haxtheweb/utils/lib/user-preferences.js` and read and written only through that module (`readPreference` / `writePreference`, `readPreferenceEntry` / `writePreferenceEntry` for one entry per person, panel or video). It is stored in the user-scaffold profile (`profile.preferences` in `user-scaffold-ltMemory`), never under an element's own localStorage key. Each entry declares five things. (1) **Key**: `<namespace>.<camelCaseName>`; the namespace is the element's tag when one element owns the setting (`hax-tray.align`) and a system name when more than one element means the same thing (`hax`, `reading`, `media`, `admin`, `goggles`). (2) **group**: where My Settings lists it under Saved on this browser; give it a `pref_<key>` label there (haxcms-browser-settings) in the same PR, so the person can see and clear it. (3) **sync**: `person` for how this person reads, listens and works (it may follow them to another device once a backend keeps settings) or `device` for this screen or this shared browser (panel positions, open rails, a map keyed by several people's names). (4) **default**: the value with nothing stored; writing it forgets the setting, so only real choices are kept, and `null` means the element decides. (5) **schema**: what a value may be, in a JSON Schema subset; a value that doesn't fit is not written, and a stored one that doesn't fit reads as unset. Shared decisions: when two elements store the same meaning, they share one system key and follow each other live through `hax-preference-changed` (dark mode, sound, list density, transcript and narration placement); never keep two copies of one choice. Renaming or merging lists the old key or older profile name in `legacy`, so a saved choice carries over and the old key is removed. Kept apart on purpose: learner progress and other records of what someone did (`profile.sites`, sent as xAPI), session state, the sign-in token and editor data; a setting is never an xAPI statement. When a backend keeps settings for a person, it stores only `sync: "person"` keys and checks them against `describePreferences()`, the same registry as JSON. Enforced by `registerPreference` (it refuses a key without sync, default and schema), the registry tests, and `node scripts/rule-checks.mjs preference-keys` (no new localStorage keys) in haxtheweb/webcomponents. Tracking: <https://github.com/haxtheweb/issues/issues/3454>. Rationale: KNOWLEDGE.md entry "Remembered settings: one registry, one shape".

### Tracking Is Visible to the Person Tracked
- **Rule ID**: `ea643795-98bc-47fb-bf31-999644a48f77`
- **Scope**: `webcomponents`
- **Content**: Any feature that records what a person does (xAPI statements, page completion, progress, remembered interaction state, presence) gives that person a way to see, in the interface where it is recorded, what is recorded about them and what counts toward completion. A view only editors or admins can open (the "what's tracked" lens in edit mode) does not meet this on its own; the learner needs the same answer about their own data. When you add or change tracking in an element, make it show up in that view in the same PR, or link a follow-up issue in <https://github.com/haxtheweb/issues>. Nothing is recorded that the view cannot show. Rationale: KNOWLEDGE.md entry "Tracking is translucent: visible to the tracked, abstract by default".

### Tracking Records the Outcome, Not the Stream
- **Rule ID**: `2e0e8483-8e58-4854-b6f9-f28f77aec17b`
- **Scope**: `webcomponents`
- **Content**: Tracking stores the smallest record that answers the question being asked (did they go through the page, did they finish the activity), not raw behavior. Collapse positional and "seen" signals (scroll depth, element visibility, checkpoints, time ticks) in the client into one outcome record; do not send a statement per signal. Once an outcome is complete it stops being recorded, and it never fires twice in one visit. Thresholds forgive (about 80% of checkpoints seen, never pixel-exact). A new statement type names what reads it (a report, a completion rule, the tracked view); if nothing reads it, it is not recorded. Rationale: KNOWLEDGE.md entry "Tracking is translucent: visible to the tracked, abstract by default".

### xAPI Statements Conform, and Answer Keys Stay Stable
- **Rule ID**: `6150b048-e030-467c-b1f7-2ceaa271f00e`
- **Scope**: `webcomponents`
- **Content**: Every xAPI statement a HAX element sends conforms to xAPI 1.0.3: it validates against the statement schema, scores sit within their min and max, and each `result.response` and `correctResponsesPattern` follows the grammar of its interaction type. Extensions HAX writes live under `https://haxtheweb.org/xapi/extensions/`. Interaction component ids come from the option itself (`componentIds()`, `c-` plus 8 hex characters), never from its position, so reordering options does not change an answer key and results stay comparable across edits and over time. Test new or changed statements with `validateStatement()` from `scripts/lib/xapi-conformance.mjs` (browser tests: the `xapi-validate` server command); `yarn test:scripts` runs the conformance suite on every pull request.

### SSR Safety & Enhancement Audit
- **Rule ID**: `1b8b8a93-0458-41f9-85a4-ba8d16923765`
- **Scope**: `webcomponents`
- **Content**: When creating a new component or theme, or working in an existing one, audit it for server-side rendering (SSR) without assuming issues exist. HAXcms server-renders elements with Lit SSR (`@lit-labs/ssr`) plus a small inert DOM shim. `hax audit ssr` (report-only, in the `create` repo) shows how an element fares; run it and read the saved HTML (`--save-html`). The server runs only the constructor, `willUpdate` and `render`; `connectedCallback`, `firstUpdated`, `updated` and `disconnectedCallback` do not run. Safety: (1) Keep the constructor, `willUpdate`, `render` and anything they call free of `document.body`, `document.head`, `localStorage` / `sessionStorage`, `location` and layout measurements. The shim supplies an inert `window`, event listeners, `matchMedia`, observers and query / child / class / style APIs, so those do not throw but find nothing, and `getBoundingClientRect` returns zeros. (2) Put browser-only work, including reading storage and measuring layout, in `connectedCallback`, `firstUpdated` or `updated`. (3) Guard any browser API the server can reach with `globalThis` (`typeof globalThis.document !== 'undefined'`, `globalThis.localStorage && ...`) or a try / catch, never a bare `window` / `document` reference. (4) Add listeners and observers in `connectedCallback` and remove them in `disconnectedCallback`, so they keep working if the element is moved. (5) Keep import-time side effects out of helper modules; an element module defining its own tag is expected. (6) Load browser-only dependencies with dynamic `import()` from client-only lifecycle methods. (7) An element that cannot render on the server (WebGL, audio, real layout) sets `static ssr = false`, optionally with `static ssrSkipReason`, instead of throwing. Enhancement (go beyond not breaking): (8) Make the first render useful without JavaScript: default text, slotted content and attribute defaults should produce meaningful HTML on the server, not an empty shell. `radar-chart` is a good model, its server output holds the SVG, a text description and a data table. (9) The shim's `children` is empty, so data the first render needs must arrive through properties or attributes, not be read from light DOM children after upgrade; if an element keeps authored data in light DOM, make sure the render is still meaningful without it. (10) In templates, use attribute bindings instead of property bindings on native elements: `?checked` / `?disabled` rather than `.checked` / `.disabled` (SSR writes `.checked=${false}` out as `checked="false"`, which browsers read as on until hydration), and `src=${v}` / `href=${v}` (with `ifDefined` when it can be undefined) rather than `.src` / `.href` (SSR does not write a property binding at all, so an `<iframe .src=${url}>` reaches the server HTML with no address). `hax audit ssr` flags both. (11) Put attributes that crawlers or styles need (RDFa `typeof`, state that CSS selects on) in the rendered template, a reflected property or authored content, not in `setAttribute` calls inside `firstUpdated`, which the server never runs. (12) Prefer a deterministic `render()` (no `Math.random()`, `Date.now()` or generated ids), so server and client output match, and use `static styles` rather than runtime-injected styles. Randomness is rare but allowed when it is the feature, such as a random page button or haxtheweb.org's random theme pick. Then prefer making the choice at interaction time (HAXcms's `x/random` route picks on click) or in a client-only lifecycle (`connectedCallback`, `firstUpdated`), so what the server writes stays stable. (13) If the content lives only in a property or in the shadow render (a video address, a number, images), provide a `progressiveEnhancement` hook in `haxHooks()` that returns fallback light DOM markup (a link, text, an `<img>`) for crawlers, RSS, markdown exports and no-JS readers. HAX runs the hook on save and appends its output after the element's existing light DOM children, so make it save once: either set `saveOptions.wipeSlot: true` when the element has no authored slot content to keep, or mark the fallback (`data-prog-fallback`) and remove it in an `editModeChanged` hook when edit mode starts. Put it in a slot the shadow root does not render (the default slot when only named slots are rendered, or `slot="prog-fallback"`) so it is never drawn beside the real element, escape every value and accept only http(s) or relative URLs. (14) For themes, keep the skip link and named regions in the server-rendered template and do not depend on `document.body` or global state at import time. When the audit finds a gap, fix it if it is in scope of the change; otherwise note it so it can be tracked. Rationale and test cases: KNOWLEDGE.md entry "SSR audit of checklist, reflective nudge and radar chart".

### i18n — Locale URLs Name the Shipped English File
- **Rule ID**: `47905658-f1c9-448d-99e5-9e933bdc6990`
- **Scope**: `webcomponents`
- **Content**: An element points the i18n manager at its locales by naming its English locale file and stepping back to the folder: `new URL("./locales/<tag>.en.json", import.meta.url).href + "/../"` (from `lib/`, `../locales/<tag>.en.json`). This applies to `registerLocalization` and to the haxProperties `i18n-manager-register-element` event alike. Never point `new URL()` at the folder (`"./locales/"`, `` `./locales` ``) or at a language file the element does not commit (such as a scaffold's `.ar.json`): bundlers using `@web/rollup-plugin-import-meta-assets` fail on both (EISDIR on 1.x, ENOENT on every version). Name the file literally, never with a runtime expression such as `` `../locales/${this.tag}.es.json` `` (`tag` is static, so on an instance that is `undefined`, and a bundler cannot resolve it). A base element that sites subclass with their own tag passes `namespace: "<tag>"` so the subclass still loads its translations. The `"/../"` resolves back to `locales/`, so the runtime fetch is identical unbundled. Anchor on English because it is the one locale file every element commits (feature PRs are English-only). An element with only haxProperties locales anchors on a haxProperties file it ships. A bundled site still copies element `locales/*.json` next to the emitted anchor asset if it wants languages beyond the anchor. Enforced in haxtheweb/webcomponents by `yarn lint:locale-urls` (blocking in `yarn precheck` and CI). The `hax webcomponent` templates ship `<name>.en.json` and anchor on it. Extends haxtheweb/issues#1616. Tracking: <https://github.com/haxtheweb/issues/issues/3402>.


### Test IDs Are a Contract With Scripts
- **Rule ID**: `85995bb2-6ec9-4b0a-a317-9893d36c90c2`
- **Scope**: `webcomponents`
- **Content**: Playwright tests and the automated tutorial videos (haxtheweb/issues#3474) find editor controls by accessible role and name first (getByRole), which also checks accessibility. Where a control has no stable accessible name (its label changes, like the Edit/Save button), repeats, or is a drag target, it gets a data-testid (Playwright default for getByTestId, which also finds it inside open shadow roots). Names are <element>-<control> in kebab-case, stable and never translated (hax-tray-content-add, haxcms-site-editor-ui-edit-save); repeated controls add what makes them unique (hax-gizmo-browser-popular-video-player). Only inside shadow DOM and app/admin UI (editor, Merlin, outline designer, workbench, settings), never on the host or light DOM of a HAX-capable element, so nothing reaches saved content and no front-end API changes. Renaming or removing a test ID is a breaking change for the scripts: update them in the same PR. haxtheweb/issues#3478.

## ⚙️ Build & Development Workflow

### Check status.hax.cloud Before Calling a HAX Service Down
- **Rule ID**: `4a97ad12-73ae-4224-9790-978ccc6dfec8`
- **Scope**: `global`
- **Content**: Before reporting a hosted HAX service or CDN as down (cdn.hax.cloud, cdn.webcomponents.psu.edu, haxtheweb.org, hax.cloud, browser.hax.cloud, learn.hax.cloud, lab.hax.cloud, webcomponents.hax.cloud, hax.psu.edu), read the status data at https://raw.githubusercontent.com/haxtheweb/status/HEAD/history/summary.json (human view: https://status.hax.cloud), which is checked every 15 minutes. If it shows the service up, treat your failure as local (sandbox network allowlist, proxy, DNS or cache), say so, and don't file an outage. If it shows the service down, link the open outage issue in https://github.com/haxtheweb/status/issues instead of opening a duplicate in the unified queue.

### Testing — Use the Repo's Own Runner Config
- **Rule ID**: `646fc5cf-6f1f-47e0-b48c-c54544cda490`
- **Scope**: `webcomponents`
- **Content**: When running element tests locally, use the repo's own `web-test-runner.config.mjs` (e.g. `yarn test` from the element directory, or `--config=../../web-test-runner.config.mjs`), not a hand-written or stripped-down config. It supplies the `process` shim the test page needs and the raised per-test timeout; without them healthy suites fail with `process is not defined` or time out, which is easy to misread as an environment limit. If a custom config is unavoidable (for example to point at a different browser binary), spread the repo config and override only the launcher.

### Testing — Poll, Don't Sleep
- **Rule ID**: `932f6cd4-90a9-451c-98af-4fb577007f9d`
- **Scope**: `webcomponents`
- **Content**: Do not wait for asynchronous work in tests (or e2e flows) with a fixed `setTimeout`/sleep. Poll for the condition the test actually needs (a property, attribute, rendered node or dialog) with a bounded timeout, so a slow CI runner passes and a real failure still reports the real assertion. Use fixed waits only to prove that something does not happen.

### Testing — Property Tests For Untrusted Input
- **Rule ID**: `4e5b2533-8d87-4d77-b303-2d2907a78339`
- **Scope**: `global`
- **Content**: New or changed code that sanitizes, validates, parses or saves untrusted or bulk input (HTML/URL sanitizers, path and name validators, importers, `saveOutline`-style bulk writes) ships with a fast-check property test next to its example tests. Follow the HAX fuzz convention (<https://github.com/haxtheweb/issues/issues/3272>): read parameters through the repo's `fuzzConfig()` helper (`test/_helpers/fuzz-config.cjs` in `create` and `haxcms-nodejs`, `scripts/test-setup/fuzz-config.mjs` in `webcomponents`) with a fixed `defaultSeed`, never a bare `{ numRuns }` that draws a new random seed on every CI run; name the file `*-fuzz.test.js` so `test:fuzz` hunt mode picks it up (`.js`, not `.cjs`, where the repo allows it, because the OpenSSF Scorecard Fuzzing check only scans `.js`/`.jsx`); and when a hunt finds a failure, fix it and pin the shrunk counterexample as a fast-check `examples` entry or a plain test so the default run guards it. Replay a reported failure with `HAX_FUZZ_SEED=<seed> HAX_FUZZ_PATH=<path>`. Properties state what must always hold ("never throws", "never lets a `javascript:` URL through", "output equals the old implementation"), not one expected output.

### Async Results Must Not Overwrite Newer State
- **Rule ID**: `35309388-b7be-40ca-88a9-539fe1dd4b0d`
- **Scope**: `webcomponents`
- **Content**: When an asynchronous lookup (IndexedDB, fetch, storage) assigns to a component property, check that the property has not been set in the meantime before assigning (compare against the value read when the lookup started, or only assign while it is still unset). Otherwise a late result silently clobbers a user or test action, producing intermittent failures that depend on timing.

### Never Rely on querySelectorAll Across Elements That May Stub It
- **Rule ID**: `896ecfa1-8965-4c06-a3ab-31c7e7eb28bf`
- **Scope**: `webcomponents`
- **Content**: Some elements override `querySelectorAll` (for example `video-player`'s SSR stub, which returns `[]`), so shared helpers that call `el.querySelectorAll(...)` on an arbitrary element can silently do nothing. In shared code call the platform method directly (`Element.prototype.querySelectorAll.call(el, selector)`) or walk `el.children`/`el.childNodes`, and keep SSR stubs inert only for the element's own use. Tests for such helpers must assert that the expected node or object is actually found (and, for removals, that it is gone), not merely that the call did not throw; a failed assertion on a DOM node can also hang the test page until the runner's finish timeout.

### Memory — Nothing Outlives a Removed Element
- **Rule ID**: `8e6a9af3-0301-4c48-b75f-fcff2fc928e6`
- **Scope**: `webcomponents`
- **Content**: An element that is removed from the page must leave nothing reachable behind; long editing sessions otherwise grow without bound (haxtheweb/issues#3237). Four patterns caused every leak found so far, and each has a fix: (1) MobX `autorun`/`reaction` created in a `constructor` — create it in `connectedCallback`, keep the disposer, dispose it in `disconnectedCallback` (a constructor runs once, so it can neither be disposed when the element never connects nor recreated after a reconnect); (2) a class that fills `this.__disposer` without a `disconnectedCallback` that runs it — add one; (3) a `responsive-utility` registration (`"responsive-element"` event or `registerResponsiveElement()`) without `unregisterResponsiveElement()` on disconnect — its ResizeObserver keeps the element alive; (4) markup parsed in the live document only to be read back (`document.createElement("div").innerHTML = …`, `document.createRange().createContextualFragment()`) — custom elements in it upgrade and register globally; parse in `document.implementation.createHTMLDocument("")` or a `<template>`. The `haxtheweb-leaks/*` ESLint rules flag all four (existing hits are suppressed, so only new code is reported). `yarn test:leaks` (`scripts/leak-check.mjs`) proves it at runtime: it builds each HAX-capable element in the folders you changed from its first `demoSchema` entry, attaches and removes it repeatedly in Chromium, and fails on anything that grows with the cycles (global listeners, observers, timers, animation-frame loops, globalThis stores, uncollected instances) that `scripts/leak-check.baseline.json` does not already list for that tag; `--tags a-b,c-d` or `--all` widen it. When a fix removes an element's leak, refresh its baseline in the same PR (`yarn test:leaks:baseline --tags <tag>`) so the leak can't come back. When a fix removes a lint hit, prune its suppression (`npx eslint <files> --prune-suppressions`): ESLint fails on suppressions that no longer occur.

### Perf Check Before Core Front-End PRs
- **Rule ID**: `13166db2-909f-4a34-87d1-1b697834eb4b`
- **Scope**: `webcomponents`
- **Content**: Before opening a PR that touches `haxcms-elements` core (store, site builder, router, theme base classes), the site menu, i18n, or a theme, run the haxcms-nodejs perf harness against the monorepo source: `NODE_ENV=development HAXCMS_WEBCOMPONENTS_ROOT=<your webcomponents checkout> npm run perf:memory -- --short` in a haxcms-nodejs checkout (about 90 seconds), once on `master` and once on the branch, and compare the per-visit numbers (heap, DOM nodes, listeners, live MobX reactions, observed detached nodes, i18n registrations). If any moved, put the before/after in the PR. For load-time changes run `npm run perf:lighthouse -- --short`; for changes whose cost grows with page count run `npm run perf:scale -- --sizes 100,500,1000`. Lighthouse alone does not catch memory regressions. See https://github.com/haxtheweb/haxcms-nodejs/tree/main/test/perf (haxtheweb/issues#3245).

### New Themes Ship With the Editor Demo Link
- **Rule ID**: `8369fe15-5bae-4fb0-9f49-ca30193a6569`
- **Scope**: `webcomponents`
- **Content**: When a PR adds a new HAXcms theme (or reworks an existing one), hand it over with the editor demo deep link as well as the theme's own demo: `<vercel-preview>/elements/haxcms-elements/demo/index.html?theme=<theme-tag>` (for example `https://webcomponents-git-<branch>-haxtheweb.vercel.app/elements/haxcms-elements/demo/index.html?theme=vhs-blog-theme`). That demo loads the theme in a real HAXcms site with site content, the top bar and edit mode, so the theme is reviewed in context of site content rather than only its own demo page. Put the link in the PR body and in the reply that reports the PR.

### Outline Designer Changes Run the Fuzzer
- **Rule ID**: `0cf20bb0-0afa-4c6a-9100-e76f76a5cc1a`
- **Scope**: `webcomponents`
- **Content**: outline-designer is how bulk structure changes happen; what it shows must be exactly what `saveOutline` stores. Before opening a PR that touches `elements/outline-designer`, the outline editor dialog or site admin Structure section, the editor's outline save/response handling, or `saveOutline` in either backend, run the outline fuzzer in haxcms-nodejs against that code (`NODE_ENV=development HAXCMS_WEBCOMPONENTS_ROOT=<your webcomponents checkout> npm run fuzz:outline -- --seeds 1-10 --ops 200`; add `--base-url` for a haxcms-php instance). It makes hundreds of seeded edits through the real designer and real save path and checks every save; a failure prints a shrunk minimal list of edits that reproduces it (`--replay`). Every failure is a real bug or a fuzzer bug: never merge with one unexplained. Keep the existing outline-designer contract fixture tests passing in both backends too. See https://github.com/haxtheweb/haxcms-nodejs/tree/main/test/fuzz (haxtheweb/issues#3252).

### HAX CLI Usage
- **Rule ID**: `ip9IudNwZrZQsyk4ggvCzH`
- **Scope**: `global`
- **Content**: When running hax commands don't do npx, instead use the local copy that we have as it is always the latest or even experimental as the source starts with this machine.

### Web Component Scaffolding
- **Rule ID**: `E9Zioqke3Y0gdnWB08XQn8`
- **Scope**: `webcomponents`
- **Content**: All new elements in the monorepo must be created using the `hax webcomponent` CLI command to ensure uniformity, including generation of demo, packaging, and distribution files. Do not create webcomponent directories or files manually in the monorepo — always scaffold with the CLI tool first.

### Element Docs Setup
- **Rule ID**: `f3c7716773784e8f94254a`
- **Scope**: `webcomponents`
- **Content**: Every element in the webcomponents monorepo ships its documentation data. Scaffold with `hax webcomponent <name> --y --no-i` and never pass `--no-docs` there: in the monorepo the scaffold adds `node ../../scripts/extract-element-docs.mjs --write .` to the end of the element's `build` script, which writes `lib/<tag>.docs.json` for `<documentation-player>`. After changing an element's properties, HAX settings, slots or events, run `yarn run build` in its folder and commit the refreshed docs data. Walkthroughs (`lib/<tag>.motion.json`) and video tutorials (`lib/<tag>.video.json`, written by `scripts/link-element-tutorial.mjs`) sit next to it; check walkthroughs with `node scripts/extract-element-docs.mjs --status <element>`.

### HAX Site Scaffolding
- **Rule ID**: `hax-site-scaffold`
- **Scope**: `haxcms`
- **Content**: When creating HAXcms sites for testing or any purpose, always use the `hax site` command to generate the site. This ensures the site is created in the standard deployment location with the correct structure, theme configuration, and follows HAXcms conventions. Do not create site directories or files manually — always scaffold with the CLI tool first.

### HAXcms Page Creation via CLI
- **Rule ID**: `tRwt1R0Bv54nuHgEfl8IWe`
- **Scope**: `haxcms`
- **Content**: Always create HAXcms site pages through the `hax` CLI (`hax site node:add` or `hax site site:items-import`), never by manually creating page directories or hand-editing `site.json`. Manual page creation bypasses the CLI's page-id generation, slug/location management, and atomic `site.json` updates, which corrupts the JSON Outline Schema structure and breaks the site in production. The CLI owns page structure; the agent only owns page content.

### No Traditional Build Prompts
- **Rule ID**: `pCcVD8jgmc7zHeHTDEBzD1`
- **Scope**: `global`
- **Content**: Do not ask or prompt to run traditional build commands in this monorepo as they are not used.

### HAXcms Theme Build
- **Rule ID**: `cfypZRDQLaJ6XsXtEaveWT`
- **Scope**: `haxcms`
- **Content**: Any time changes are made to a HAXcms site theme using classes that inherit from HAXCMSLitElement, run `yarn run build` at the end instead of manually editing the custom-elements.json file.

### HAXcms Site Custom Code — Build On HAXCMSLitElementTheme
- **Rule ID**: `Z61LdOQ98DTTLRwen7tL9T`
- **Scope**: `haxcms`
- **Content**: Code in a HAXsite's `custom/` folder (custom themes and site-specific elements bundled into `custom/build/custom.es6.js`) builds on the HAXcms base class instead of bare third-party imports. Custom themes extend `HAXCMSLitElementTheme`, and custom code takes its common needs from that same module, `@haxtheweb/haxcms-elements/lib/core/HAXCMSLitElementTheme.js`, which exports `html`, `css`, `svg`, `mathml` and `unsafeCSS` (lit), `store` (the HAXcms site store) and `autorun` / `toJS` (mobx). Site-specific elements that are not themes extend a HAX base class such as `DDD` from `@haxtheweb/d-d-d/d-d-d.js`. Do not import `lit`, `mobx` or other bare third-party packages in `custom/`: the site's import map only maps `@haxtheweb/` for `custom/build/`, so bare imports fail in the browser, and bundling a second copy of lit or mobx into the custom build duplicates the platform's own and splits the site store.

### HAXcms Themes Reuse Core Elements, Restyled
- **Rule ID**: `cbad7cc2f7a14cabaf4d78`
- **Scope**: `haxcms`
- **Content**: A HAXcms theme, bundled or a site's `custom/` theme, generated by a tool or written by hand, builds its chrome from the elements HAXcms already ships. It restyles them for its own look (its own design system) instead of rebuilding them in its own markup. Use `site-title` for the site name and home link, `site-menu` (or `HAXCMSMobileMenu()` / `HAXCMSFlexMenu()` from `HAXCMSMobileMenuMixin`) for navigation, `site-menu-button type="prev|next"` for pagers, `site-breadcrumb` for the trail, `site-active-title` for the page title and `site-region` for content regions. Reach for the others in `@haxtheweb/haxcms-elements/lib/ui-components/` (`site-search`, `site-active-media-banner`, `site-print-button`, `site-modal`) before writing an equivalent. These elements already read the site store, follow edit mode (they go inert and dim while editing), honor page settings such as "hide page title", and carry HAX's accessibility and i18n fixes. A hand-built copy loses all of that and drifts. Style them through what they expose: their CSS custom properties (`--site-title-*`, `--site-menu-*` and the `--map-menu-*` it passes down, `--site-menu-button-*`, `--site-breadcrumb-*`), `::part()` (for example `site-title::part(site-name)`), slotted content (`site-menu-button` takes visible text in its `prefix` / `suffix` slots, and that text becomes its accessible name), and light DOM where the element renders there (`site-active-title h1`). Import them with explicit `.js` paths under `@haxtheweb/`. When a look needs markup a core element can't produce (a bulleted 1990s link list that `site-menu` / `map-menu` can't draw), keep the element's engine and draw only the markup. Read the data from the store HAXcms already computed (`store.routerManifest`, which drops unpublished pages, plus `store.activeId`; honor `metadata.hideInMenu`) or from `site-query`, and use core routes for behavior (`x/random` for a random page). Don't re-walk the raw manifest or reimplement routing. This also keeps heavier element stacks off the page when the theme doesn't use them. Build your own markup only for things HAXcms has no element for (a visitor counter, badges, a marquee). Make it follow edit mode the way core does, for example with the `--haxcms-theme-parts-edit-mode-active-*` values. If a core element lacks a styling hook a theme needs, open an issue in https://github.com/haxtheweb/issues to add one rather than forking the element. Previews that cannot load HAX (a generator's static wizard preview) may draw plain-HTML stand-ins, but the theme itself uses the real elements.

### Playful Themes Still Meet WCAG 2.2 AA
- **Rule ID**: `4dbbac4e61b94f5ead165f`
- **Scope**: `haxcms`
- **Content**: A theme can look as loud as it likes (1990s homepages, retro TV, games), and it still meets WCAG 2.2 AA. Keep the look and add the mechanism; don't tone the look down to dodge the rule. (1) Anything that moves, scrolls or blinks for more than 5 seconds (marquees, blinking tags, wobbling or shimmering titles, cursor trails, and core motion such as `site-menu-button`'s pulse) stops with a visible, labeled control in the theme's own style (a real checkbox or `aria-pressed` button, not a hover-only pause). Have it start on when `prefers-reduced-motion: reduce` is set and remember the choice. Without script (static copies), stop motion with the media query and a CSS-only control (`:has(input:checked)`). (2) Nothing flashes more than three times a second. (3) Every text and background pair in every palette passes 4.5:1 (3:1 for large text), checked by an automated test over all palettes, not by eye. (4) Decorative glyphs in generated content (bullets, stars, sparkles) carry empty alt text (`content: '★ ' / ''`, with a plain `content` first as fallback) or `aria-hidden`. Novelty numerals (visitor counters, odometers) have one text alternative read as a sentence. (5) Fixed-size novelty boxes (88x31 badges) size text in `rem` and use `min-height` so text zoom doesn't clip. (6) Cursor and hover effects skip touch, use passive listeners and turn off in edit mode. (7) Run axe-core (WCAG 2 A/AA tags) over open shadow roots on every look before calling it done, and fix what it reports. The GeoCities Generator theme (https://github.com/rickmanelius/geocities-haxcms) is the reference.

### HAXcms Themes Work in Edit Mode on a Phone
- **Rule ID**: `c8d48812b1914c97b978f2`
- **Scope**: `haxcms`
- **Content**: Every HAXcms theme, bundled or a site's `custom/` theme, generated by a tool or written by hand, must stay usable while editing on a 360px wide phone, not just while viewing on a desktop. (1) If the theme makes room for the HAX tray with `:host([edit-mode]){margin:var(--hax-tray-element-align-margin, ...)}`, it must also reset that margin with `:host([edit-mode][tray-status="collapsed"]){margin:0}` and `@media (max-width:800px){:host([edit-mode]){margin:0}}`, the way `polaris-flex-theme` does. The tray is about 350px wide, so without the reset a phone page is squeezed into a sliver about 90px wide. (2) Multi-column layouts collapse to one column at the theme's mobile breakpoint (900px or 800px in sibling themes; a smaller one such as 640px is fine if the layout still fits). Grid tracks use `minmax(0,1fr)` and flex or grid children that hold content get `min-width:0`, so long words and wide HAX elements can't push a column past the viewport. (3) Display type (site titles, page titles, banners) is sized with `clamp()` and wraps with `overflow-wrap:anywhere` instead of overflowing its box. (4) Decoration (backgrounds, flames, tape, badges, cursor effects) never takes layout space from content, and motion effects pause in edit mode. (5) The skip link (`href="#contentcontainer"`) is the first thing in `render()`, and the `contentcontainer` > `slot` > `<slot>` contract stays intact. (6) Check it before calling a theme done: render it with `edit-mode` and the tray variables set at 360px, 412px and 1280px. The page must not scroll sideways (`document.documentElement.scrollWidth` equals the viewport width), the main content column must be nearly the viewport width on phones, and the desktop layout must be unchanged. Generators that make themes (such as the GeoCities Generator) should run this as an automated test over every look they produce. See `hax-theme-builder` and `hax-site-generator`.

### HAXcms Themes Make the Values They Draw Editable In Place
- **Rule ID**: `09500396469d416a096379`
- **Scope**: `haxcms`
- **Content**: When a theme draws a site or page value itself (the site title, site description, site icon, banner or logo, the license, the author's name, image, email or social links, or a page's title, description, icon, image or tags, in a hero, header, footer, sidebar or card), it wraps that value in `haxcms-in-place` with the value's address, so a logged-in person can change it where it is drawn. The addresses are a fixed allow-list in `@haxtheweb/haxcms-elements/lib/core/utils/HAXCMSInPlaceFields.js`: `site:title`, `site:description`, `site:icon`, `site:image` (its alt text saves as `site:imageAlt`), `site:logo` (where the platform allows SEO settings, `seoManifest`), `site:authorName`, `site:authorImage`, `site:authorEmail`, `site:authorSocialLink`, `site:authorSocialLink2`, `site:license` (where it allows author settings, `authorManifest`), and `page:title:<id>`, `page:description:<id>`, `page:icon:<id>`, `page:image:<id>`, `page:tags:<id>` for any page, not only the active one. Pass the address of the value actually shown: when a theme falls back from one value to another (the page's image, else the site's; the site title, else the author's name), the address follows what is drawn, and an inherited image is addressed to the page that owns it. Mark the drawn text with `data-in-place-text`: `<haxcms-in-place address="site:description"><span data-in-place-text>${description}</span></haxcms-in-place>`. For an icon, image or a value changed in a panel (the license, email, social links, tags) pass the saved value as `.value` (and `.alt`; tags as their list or comma separated text), and draw a pick before it is saved: draw `this.inPlaceDraft(address, saved)` where the saved value goes (`HAXCMSLitElementTheme` has it; a theme's own header or banner element adds the `HAXCMSInPlaceDrafts` mixin from `@haxtheweb/haxcms-elements/lib/core/utils/HAXCMSInPlaceDrafts.js`), which follows the `haxcms-in-place-draft` event (`{address, value}`, `null` for the saved value again). Keep one wrapper whether the value is empty or set (an "Add …" prompt and the value in the same `haxcms-in-place`), so a pick drawn in place of the prompt keeps its panel open. Wrap a value drawn as a link outside the link, as `site-title` does, never inside it, so no button sits in a link. The core elements already do this (`site-title` for the site title, `site-active-title` for the page title and the page icon beside it, `site-active-media-banner` for the page image and description, `site-active-tags` for the page's tags), so a theme that uses them gets it without writing anything; prefer them to drawing those values by hand. When a value is drawn on top of another (a title over its page's image), wrap each: over the text the text's control is offered, elsewhere the image's; give a full-width image's wrapper the `inset` attribute so its outline is drawn inside it, and `display: block` so it keeps the width. Do not add a theme's own edit buttons, bars or forms for these values: every value has one control (a rounded square pencil, the top bar's primary button, inside the value's top end corner, so the pointer stays on the value on its way to it; an image or icon also opens on a double click, and an image takes an image file dropped on it), one save and one toast, the same in every theme. Give a value room for that pencil: a long one-word title wraps (`overflow-wrap: anywhere`) rather than running off a phone screen. To visitors, on a server-drawn page, in Preview and in edit mode the wrapper is `display: contents` and adds nothing, so the theme's layout and theme-shell numbers do not change. Nothing changes in place while the page is open in HAX (edit mode): the editor owns the page then, and the editor refuses any in-place save it is sent. A value a theme hides when it is empty can still be drawn for logged-in people outside edit mode, so its "Add …" prompt shows (journey-theme's "Add a banner" band); the base class's `editsInPlace` getter (logged in and not editing) says when. A value drawn inside a link the whole of a card is (a post card), is drawn for that time without the card link around it: the title becomes the link and a cover link under the values keeps the rest of the card working, so no control sits in a link; a page's title in a list of page links the theme draws (a footer's page grid) is wrapped outside its link the same way; the pages a route lists (tag results) are navigation, like a menu, and are not wrapped. Text drawn inside a picture (an element with `role="img"`, like a TV screen's animated title sequence) is part of that picture, not text to type over: it needs no wrapper when the same value is drawn, wrapped, elsewhere on the page; where the picture is the only place the value is drawn, wrap the picture with the `panel` attribute and pass the text as `.value`, so the pencil opens a text field in a panel (vhs-blog-theme's TV on the shelf). Only addresses on the allow-list do anything; a new field is added to that list and to both backends' fixed operations, never invented in a theme. Import `@haxtheweb/haxcms-elements/lib/core/micros/haxcms-in-place.js`. Checked in webcomponents by `scripts/in-place-values-check.mjs` (the in-place-values workflow): every theme in themes.json is opened logged in with marker values, on a page and then on the tags route and a missing page (the site's values only), and a value drawn without an available wrapper fails the pull request; a new theme has no baseline entry.

### Command Automation
- **Rule ID**: `PacOyoQW2aIyaTO3R6asNL`
- **Scope**: `global`
- **Content**: If you have been told to keep running commands without interruption, ensure that when running commands in hax ensure that the `--y` and `--no-i` and `--auto` commands are correctly used in order to ensure that there's no questions asked of the human or launching off into a new window / process. Otherwise a command to display the site when in a prompting exchange could lead for it to open in a new window and get stopped.

### Version Control
- **Rule ID**: `edaXma3ZIiHZ86GyX4MoSu`
- **Scope**: `global`
- **Content**: github cli is installed just read the output of it instead of asking me to verify.

### Cross-Repo References — No Local Paths
- **Rule ID**: `bAKMWCMrqRLGdWmuNWgVUw`
- **Scope**: `global`
- **Content**: When one HAX repo, rule, skill or doc refers to another, use its public URL (`https://github.com/haxtheweb/<repo>`, or `https://raw.githubusercontent.com/haxtheweb/<repo>/<branch>/<path>` for a single file), never a path on someone's machine such as a home-folder checkout. Many agents run in the cloud and cannot see a local checkout. Instructions for a person at a terminal should be relative to their own clone.

### Node.js Version — Latest LTS
- **Rule ID**: `92dfb3b2-1c32-42dc-89c3-0f4ae66f7227`
- **Scope**: `global`
- **Content**: User prefers to always use the latest Node.js LTS release across the ecosystem (currently Node 26). Apply this to `.nvmrc`/`engines` fields, CI workflow `node-version` matrices (e.g. `actions/setup-node`), Docker base images, and local tooling. When a newer LTS supersedes 24, update this rule and all ecosystem workflows/configs in step.

### Browser Support Policy — Baseline
- **Rule ID**: `4e0800ef-32ff-42dc-83f0-bbb953d97554`
- **Scope**: `webcomponents`
- **Content**: HAX supports the current and previous release of each evergreen browser (Chrome, Edge, Firefox, Safari). In Baseline terms: **Widely available** features are used freely; **Newly available** features are allowed behind feature detection (`'x' in obj`, `CSS.supports()`, `@supports`) with a plainer path that still works without them; **Limited availability** needs a reason in the PR plus the same detection. No polyfills, and no dependency added only to fake a platform feature. This replaces Modern Web Guidance's default, which treats only Widely available as safe and adds fallbacks for the rest. Repos state it in `AGENTS.md` as: `**Browser Support:** Current and previous evergreen browsers. Baseline Widely available features without fallbacks; Baseline Newly available features behind feature detection with a working plain path; no polyfills.` The `baseline-js` lint is the PR-time check. Tracking: <https://github.com/haxtheweb/issues/issues/3298>.

### HAX Rules Win Over Modern Web Guidance
- **Rule ID**: `f54de8cb-0b65-4f50-98e6-43e8c2ebc4c7`
- **Scope**: `global`
- **Content**: Modern Web Guidance (MWG) and other outside agent guidance are advice; where they conflict with a HAX rule, the HAX rule wins and the PR says which advice was set aside. Known conflicts: `globalThis`; explicit `.js` paths for HAX's own imports; no native `confirm()`/`prompt()`/`alert()`; authored `http` links and resources keep working (no CSP or upgrade that breaks them); site pages stay embeddable (no `frame-ancestors`/`X-Frame-Options`); DDD tokens over raw values; no front-end API change on authorable elements. MWG's security guides (strict CSP, restricted outbound connections) are where these come up most. Browser support follows `4e0800ef-32ff-42dc-83f0-bbb953d97554`. Details and triage table: <https://github.com/haxtheweb/praw/blob/main/webcomponents/MODERN-WEB-GUIDANCE.md>.

### Outside Skills Are Version-Pinned
- **Rule ID**: `d2a1207c-b6d1-4cd6-9930-bd21b29a516c`
- **Scope**: `global`
- **Content**: Agent skills or guidance packages HAX did not write run at the exact version in `skills-lock.json` (https://github.com/haxtheweb/praw/blob/main/skills-lock.json), never `@latest` or a range; e.g. `DISABLE_TELEMETRY=1 npx -y modern-web-guidance@<version>`. MWG's `--skill-version` only tags telemetry and is not a pin; `DISABLE_TELEMETRY=1` is required in CI and scheduled jobs. A bump is its own PR updating `version`, `integrity` and `license` and summarizing what changed; `node scripts/update-skills-lock.js --check` rejects non-exact pins.

### Rules and Skills Earn Their Tokens
- **Rule ID**: `09255ba6-e67a-44ce-b8cb-f0d5e80f97ab`
- **Scope**: `global`
- **Content**: Every rule and skill section must change what an agent does. A new or substantially changed praw skill ships `evals/evals.json` whose cases record `expected_output` and `baseline_behavior` (what an agent does without the skill); content whose cases match the baseline gets trimmed, and a rule an agent would follow anyway is not added. `node scripts/eval-coverage.js` reports per-skill lines and eval coverage for trimming passes and HEOSAT evidence.

### Monorepo Dependency Verification
- **Rule ID**: `4a7c9e2b-8d5f-4e1a-9c3b-7f2e6d5a4b3c`
- **Scope**: `webcomponents`
- **Content**: If we add a dependency (import or reference) to an element in the webcomponents monorepo, verify that the dependency is declared in the `package.json` for that element before completing the change.

### Suggest Only What the Backends Can Ship
- **Rule ID**: `00413a27-a2a8-466c-b08e-c60f7fc7837d`
- **Scope**: `global`
- **Content**: Only suggest libraries, dictionaries, data files or tools whose license can ship inside the Apache-2.0 backends (`haxcms-nodejs`, `haxcms-php`): permissive licenses (MIT, BSD, Apache-2.0, ISC, public domain) or LGPL used unmodified and replaceable. For a multi-licensed package, pick the shippable option and name it. Anything else (GPL, AGPL, MPL, EUPL, CC-BY-SA, unclear) is not offered as an option at all, not even with a caveat; if nothing shippable fits, say so. Transforming LGPL data (for example expanding a dictionary into a word list) is a modification, so ship it unmodified and transform at runtime instead.

### Script Restrictions
- **Rule ID**: `SSy9vkxAqBTIcIXvYUstGA`
- **Scope**: `global`
- **Content**: The agent is explicitly not allowed to run the ubiquity script under any circumstances.

### AI Guardrails — State Assumptions
- **Rule ID**: `74cc0274-6bf2-45a0-8e06-b88254f4cf9e`
- **Scope**: `global`
- **Content**: Before implementing, state assumptions explicitly when ambiguity exists, ask clarifying questions when multiple interpretations would materially change the solution, and surface simpler alternatives/tradeoffs instead of silently choosing one.

### AI Guardrails — Minimum Viable
- **Rule ID**: `f98f5e24-c343-4c12-b1c8-d6ae9783afaa`
- **Scope**: `global`
- **Content**: Prefer minimum viable implementation. Do not add speculative features, abstractions, configurability, or defensive complexity that was not requested.

### AI Guardrails — Surgical Diffs
- **Rule ID**: `d2315f2d-f4b2-4e86-bdd0-37b2d42fef89`
- **Scope**: `global`
- **Content**: Keep diffs surgical: modify only code directly tied to the request, avoid unrelated refactors or formatting-only churn, and only remove unused code introduced by your own changes unless explicitly asked.

### AI Guardrails — Verify Outcomes
- **Rule ID**: `f15ba99a-0a0a-42a0-a413-d8dfdc8eb20b`
- **Scope**: `global`
- **Content**: Define concrete success criteria and verify outcomes using project-appropriate checks (command output, linting, runtime validation, or existing tests when applicable), then report what was validated.

### AI Guardrails — Pre-Submission Checks
- **Rule ID**: `186fad44-1725-470e-80a7-903ea54fce1a`
- **Scope**: `global`
- **Content**: Before editing in a repo, read its `AGENTS.md` and the `scripts` in its `package.json` to find the lint, format and test commands it expects; do not assume a check you ran elsewhere is the one it uses. Before pushing code or opening a PR, run the repo's `precheck` script (`npm run precheck`; `yarn precheck` in `webcomponents`), fix every failure it reports, and re-run until it passes (`precheck:fix` repairs formatting and fixable lint). Run it again after your last commit, not only after the first. Repos with a `precheck` script (`create`, `haxcms-nodejs`, `webcomponents`) also block `git push` and `gh pr create` via a Claude Code hook, but that hook only fires for those commands, run from inside that repo; a PR opened another way (for example `gh api` where GraphQL is unavailable) or from another working directory is not checked, so run `precheck` yourself first. Do not bypass it by loosening lint or format configs, adding ignore entries, or skipping hooks. ESLint alone is not a substitute: it commonly ignores test files, which Prettier still checks, so a new test file can pass lint and fail format. In a repo without `precheck` (for example `haxcms-php`), run its test suite and any lint or format-check scripts it has on the files you changed, and say in the PR description what you ran. In a sparse or partial checkout where `precheck` or its config is missing, run Prettier and ESLint directly with the repo's own config on the changed files, and say what could not be run. After pushing, check the PR's CI results (`gh pr checks`, or the REST API where GraphQL is unavailable) and, if a check fails, read its logs, fix the cause, and push again.

### AI Guardrails — CodeQL Clean On First Push
- **Rule ID**: `cd0800bf-8611-4835-a421-ad10e88b01e9`
- **Scope**: `global`
- **Content**: A PR must pass the CodeQL check on its first push; do not leave security alerts for the reviewer to send back. Before pushing, run CodeQL locally on what you changed with the same query suite and `paths-ignore` the repo's CodeQL workflow uses. In `webcomponents` this is part of `yarn precheck` (`yarn codeql` on its own); install the CLI once per session with `yarn codeql:install`, and the Claude Code push hook blocks `git push` and `gh pr create` until the scan is clean. In a repo without that script, download the official CodeQL bundle (<https://github.com/github/codeql-action/releases>), create a JavaScript database scoped to the changed folders using the repo's `.github/codeql/codeql-config.yml`, analyze with `codeql/javascript-queries:codeql-suites/javascript-code-scanning.qls`, and fix every alert that lands in a changed file; the reference implementation is <https://github.com/haxtheweb/webcomponents/blob/master/scripts/codeql-local.mjs>. Fix alerts in the code, never by suppressing them, loosening the CodeQL config or adding `paths-ignore` entries. Recurring HAX alerts to avoid while writing: `Math.random()` for ids or anything that reaches the DOM (use a counter or `crypto.randomUUID()`), single-pass or case-sensitive tag/HTML sanitization and quadratic regexes (use linear-time patterns, repeat until stable, or a real parser), assigning to object keys taken from input without guarding `__proto__`/`constructor`/`prototype`, and turning DOM text back into HTML. Say in the PR description that the local CodeQL scan ran and its result.

### HAX Skill Lookup Locations
- **Rule ID**: `c089870b608c482a847ccc`
- **Scope**: `global`
- **Content**: When looking for skills related to HAX itself (HAX-specific workflows, CLI operations, site building, web component development, the DDD design system, onboarding, issue analysis, rule management, UbD/UDL instructional design, etc.), look in the `praw` and `create` repositories rather than searching elsewhere. The canonical HAX skills live under `praw/.agents/skills/` (the authoritative registry) and `create/src/skills/` (a shipped subset that is built into `create/dist/skills/`). Check these locations first before assuming a needed HAX skill does not exist.

### Worldview Pillar Checks
- **Rule ID**: `1eaa87af-8025-4b7f-9a63-492bf0fac68a`
- **Scope**: `global`
- **Content**: For any non-trivial feature, skill, plugin, integration or architectural change in the HAX ecosystem, run the Pillar checks in https://github.com/haxtheweb/praw/blob/main/WORLDVIEW.md#pillar-checks and report the results in the PR description. Any "no" must be named with its reason and a follow-up issue in https://github.com/haxtheweb/issues. Public-facing writing should also follow https://github.com/haxtheweb/praw/blob/main/VOICE.md.

## 🤖 AI-Generated Content

### AI Content — Model Output Is Validated Before Use
- **Rule ID**: `dc5c2839-f04e-428c-a622-1e6d8cce1214`
- **Scope**: `global`
- **Content**: Wherever a model produces content or decisions in HAX (haxcms-mcp tools, AI features in app-hax, PRAW skills and agents), its response is checked against a schema before anything uses it: known ids, allowed values, length limits. A reference to an id that does not exist is dropped, never trusted, and dropping it does not fail the whole step. The reference implementation for this rule and the other AI Content rules is the Course Consultant in <https://github.com/djfusco/hax-ai-canvas>, which keeps each one in code and tests. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

### AI Content — Facts Come From the Data, Not the Model
- **Rule ID**: `5cf2787e-c2df-4184-8b61-53c42ffad9cf`
- **Scope**: `global`
- **Content**: In AI-assisted output, dates, points, counts, ids, slugs and outline order are inserted by code from the source data; the model only writes the prose around them. A list of facts, such as a week's checklist of due dates, is built by the application and never generated. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

### AI Content — A Model Never Approves Its Own Proposals
- **Rule ID**: `c0f72fdb-5537-478d-8cd1-558160984430`
- **Scope**: `global`
- **Content**: Model output is stored as proposed, and stays proposed until a person decides. When a person delegates the decision to the model, the result is labelled as such (AI-decided, AI-approved) and stays editable and reversible. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

### AI Content — Personal Information Is Stripped Before a Model Call
- **Rule ID**: `8d4e63f8-16bd-4a21-9898-c02313941dd5`
- **Scope**: `global`
- **Content**: Student and other personal information is removed from content before it is sent to any model. The person sees counts of what was removed, never the removed text. The stripping is a safeguard, not a guarantee, and the interface says so. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

### AI Content — Nothing Is Truncated Silently
- **Rule ID**: `9b2e454c-9b5b-46dc-b443-6470b3b4abe9`
- **Scope**: `global`
- **Content**: A prompt is fitted to the model's context and output limits before the call, and anything left out is stated to the person; content is never cut to fit without saying so. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

### AI Content — Cost Is Shown Before Bulk Work
- **Rule ID**: `2472221d-091f-48bc-a44f-acf03f41ce29`
- **Scope**: `global`
- **Content**: Before an operation that makes more than one model request runs, the person sees an estimate of its requests and tokens, and of its price when the provider publishes one. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

### AI Content — Tests Make No Paid or Networked Model Calls
- **Rule ID**: `cd0bc4fc-a502-4b33-8036-057882b5f0e9`
- **Scope**: `global`
- **Content**: Tests run against a scripted fake provider and never reach a real model. Judging output quality with a real model is a separate, opt-in harness, and a person reviews its report. Tracking: <https://github.com/haxtheweb/issues/issues/3353>.

## 🧠 Instructional Design

### HAX Course Units via Understanding by Design
- **Rule ID**: `a1b2c3d4-e5f6-4789-9abc-def012345678`
- **Scope**: `haxcms`
- **Content**: Designing a HAX course unit whose goal is student understanding? Use the `hax-ubd-backward-design` skill family (UbD backward design: desired results → acceptable evidence → learning experiences). Design at unit scope or larger; avoid the twin sins of activity-oriented design and coverage. Map every construct to a real, HAX-authorable element — never invent tag names. Persist each unit's design at `files/ubd/<unit-slug>.manifest.json`. Framework: Wiggins & McTighe (2005), *Understanding by Design* (Expanded 2nd ed.).

### Universal Design for Learning (UDL) Audit
- **Rule ID**: `4ab69ab2-d295-4c01-a448-1ce1689c7366`
- **Scope**: `haxcms`
- **Content**: Reviewing whether a HAX site/page reaches all learners? Use the `hax-udl-audit` skill (UDL 3.0: multiple means of Engagement, Representation, Action & Expression). Bias toward flagging Action & Expression gaps — interactive assessment blocks are the empirically-confirmed gap across the HAX training corpus. Map every guideline to a real, HAX-authorable element — never invent tag names. Framework: CAST (2024), *UDL Guidelines 3.0*.

### Learning-Science Design Matched to Learner Proficiency
- **Rule ID**: `fc4153f1-90f0-4d22-a023-fec8f492b408`
- **Scope**: `haxcms`
- **Content**: Designing or reviewing HAX instruction for adults or mixed-experience learners? Profile the learners' stage (novice, advanced beginner, competent, proficient, expert) with the `hax-proficiency-scaffolding` skill before sequencing, and fade support as proficiency rises: heavy guidance helps novices but hurts experts (expertise reversal). Fill question feedback slots at the matching level (`hax-feedback-design`), schedule later retrieval for every key concept (`hax-practice-and-retrieval`), and add stage-matched reflection (`hax-reflection-prompts`). Audit lessons with `hax-instructional-events-audit` and media use with `hax-multimedia-principles-audit`. Map every recommendation to a real, HAX-authorable element — never invent tag names. Framework: Stanney, Skinner & Hughes (2023), *ELEVATE-XR*.


## 🗂️ Project-Specific Rules

### Recurring security-audit playbook for the 5 core repos
- **Rule ID**: `759643a6db03433a9d742f`
- **Scope**: `global`
- **Content**: Recurring security audits cover create, haxcms-nodejs, webcomponents, haxcms-php, and HAXiam. Start every audit by reading that repo's SECURITY-AUDIT.md (read order, scope, commands, regression guards, reporting convention). The repo's undated security_best_practices_report.md is the canonical current state; dated security_best_practices_report_YYYY-MM-DD.md files are archived rounds. Cite findings with file:line and mark fixes with inline security comments referencing the finding ID. Report vulnerabilities via SECURITY.md private advisories, never public issues. Keep haxcms-php and haxcms-nodejs security/spec fixes mirrored in both backends.

### Mascot Name: the Future Traveler
- **Rule ID**: `7d6f9c3e-8d0c-4127-948e-e6260465fa95`
- **Scope**: `global`
- **Content**: HAX's official mascot, the little red-helmeted time traveler, is always called the **Future Traveler**: he traveled to the future to bring our ideas to life. Never call him the World Traveler, World Changer or any other variant in new copy, docs, alt text, captions, page titles or agent output; those names are retired. The art lives in <https://github.com/haxtheweb/art> under the `future-traveler/` folder (catalogued under the art manifest's `future_traveler` key); link to those paths, not the retired `world-traveler/` ones. His icons are `hax:future-traveler` (color) and `hax:future-traveler-plain` (one ink) in `@haxtheweb/hax-iconset`; use those names. The retired `hax:world-traveler` and `hax:world-traveler-plain` files stay in the iconset only so content that already names them keeps drawing; they are left out of the icon picker. The omnibar / command palette is **Merlin** in code, schemas and architecture docs only (`<super-daemon>`, `merlin-schema`, "Merlin program"); don't rename it there. Nothing front-facing says Merlin or shows a wand: on screen the palette is labelled "Search and commands" and drawn as the Future Traveler's goggles (or him wearing them), which light when it is active; the voice answers to "Ok Future" and identifies itself as "Future". His lightbulb is named **Eureka!** and stands for the moment an idea lands, not for the palette. The story behind these names is in `FUTURE-TRAVELER.md`.

### References Are Inspiration, Not Reproduction
- **Rule ID**: `9fe458c3-322c-4613-8eba-6b6d541952c8`
- **Scope**: `global`
- **Content**: When a brief names a brand, film, band, game, ride or other work ("a Wendy's style sign", "pink like the Fight Club soap", "Zelda-era pixels"), it means the idea, mood, era or technique in the abstract, not the thing itself. What HAX ships is original work: its own drawings, words and sounds, with no logos, characters, names, lyrics or traced art, and everything licensable under the repo's license. Agents do not restate this rule in replies; they raise it only when a request can be met no other way than by copying the actual work. Tracking: <https://github.com/haxtheweb/issues/issues/3462>.

### Future Traveler Eras Keep the Era Contract
- **Rule ID**: `7c80cacd-4a94-49ae-ba7f-54ed234047aa`
- **Scope**: `global`
- **Content**: Every era the Future Traveler visits keeps the era contract (<https://github.com/haxtheweb/issues/issues/3462>). It names the HAX pillar it stands on (no era, callback or feature ships without one) and its leap in how people share ideas, from the fixed list in `hax-future-traveler-registry.js`. Its cultural callbacks (music, screens, games) are things people gathered around. He keeps his five parts (helmet with HAX, goggle band, lenses, bulb) with the lens centers fixed, so the goggles line up in every era. The tear between eras is shared and never inverts or flashes; nothing changes more than three times a second, and every era stills for reduced motion. Sound is opt in, captioned and synthesized (nothing to license). Each era has one cheat code in the developer commands that travels there and plays one short effect that ends by itself, and with the goggles on the era tints them and voices the system's sounds. A new era is added in code first (drawing in `hax-network-bar/lib/hax-future-traveler.js`, record in `hax-future-traveler-registry.js`, sounds and tint in `haxcms-elements/lib/core/ui/haxcms-goggles-eras.js`, cheat code in `haxcms-era-cheat-codes.js`), then exported to <https://github.com/haxtheweb/art/tree/main/future-traveler-eras> with its `tools/export.mjs`.

## 📋 Rule Management System

### Adding New Rules
1. Add the rule to this RULES.md file under the appropriate category with a `Scope:` field.
2. Assign a unique Rule ID (UUID format for new rules).
3. Document the rule content and context.
4. Run `node scripts/build-rules.js` to validate (catches duplicate IDs + duplicate content).
5. If the rule is `global`, sync it into the agent's global rules (for Warp, its Global Rules store); if scoped, ensure the corresponding subdirectory `WARP.md` carries the prose.

### Updating Existing Rules
1. Locate the rule by Rule ID in this document.
2. Update the content while preserving the Rule ID.
3. Run `node scripts/build-rules.js` to validate.
4. Update the corresponding subdirectory `WARP.md` if it is a scoped rule.

### Rule Categories
- **🏗️ Architecture & File Structure**: Site organization, routing, file systems
- **🎨 Design System Standards**: DDD, SimpleColors, theming guidelines
- **🧩 Web Component Development**: HAX capability, accessibility, JavaScript standards
- **⚙️ Build & Development Workflow**: CLI usage, build commands, version control
- **🤖 AI-Generated Content**: features where a model produces content or decisions
- **🧠 Instructional Design**: UbD, UDL pedagogical frameworks

### Validation
- `node scripts/build-rules.js` — parses RULES.md, emits `exports/rules-global.json` + `exports/rules-by-scope.json`, reports duplicate Rule IDs and duplicate normalized content (exit code 2 on warnings).
- `bash scripts/manage-rules.sh validate` — runs the same duplicate checks plus section-header structure checks.

### Cross-References
This RULES.md file is the canonical registry. Scoped prose lives in:
- <https://github.com/haxtheweb/praw/blob/main/webcomponents/WARP.md> (webcomponents scope)
- <https://github.com/haxtheweb/praw/blob/main/haxcms/WARP.md> (haxcms scope)
- <https://github.com/haxtheweb/praw/blob/main/design-system/WARP.md> (design-system scope)
- <https://github.com/haxtheweb/praw/blob/main/WARP.md> (lean ecosystem index, always-on as the praw Project Rule)

## 🔄 Future Rule Management

All future RULES work should:
1. **Read from** this repository for existing rules
2. **Write to** this repository for new rules, including a `Scope:` field
3. **Validate** with `node scripts/build-rules.js` before committing
4. **Reference** the appropriate subdirectory `WARP.md` for scoped prose
5. **Maintain** precedence order and rule relationships
6. **Log emergent knowledge** in KNOWLEDGE.md for insights that may become rules

### Knowledge Capture Process

**For emergent insights and learnings:**
- Log decisions, patterns, and discoveries in `KNOWLEDGE.md`
- Use the structured template for consistency
- Mark potential rules with `Candidate: Yes`
- Promote stable knowledge items to formal rules in this file
- Link back to KNOWLEDGE.md entries for context and rationale

---

*This document serves as the authoritative registry for all HAX ecosystem AI agent rules. It should be updated whenever new rules are created or existing rules are modified. Run `node scripts/build-rules.js` to validate after any change.*
