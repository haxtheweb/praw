# KNOWLEDGE LOG

This document records emergent knowledge, decisions, conventions, and lessons learned while working across the HAX ecosystem. It is HAX's decision record: each entry says what was decided, why, and (where known) which options were rejected. Use this to capture context that doesn’t fit formal rules yet, or to explain the rationale behind rules.

Structure your entries using the templates below. Keep entries concise and searchable. When a knowledge item stabilizes into a repeatable rule, promote it into RULES.md and link back here.

## How to add a new knowledge entry
- Add a new entry at the top of the relevant section with today’s date.
- Prefer small, atomic entries over long narratives.
- Include links to code, commits, PRs, or files where possible.
- If this entry should likely become a rule, mark it with `Candidate: Yes`.

## Template

- Title: <short, descriptive title>
- Date: YYYY-MM-DD
- Context: <where/why this came up>
- Guidance: <what to do next time>
- Rationale: <why this is the right approach>
- Links: <related files/PRs/issues>
- Candidate: Yes|No

---

## Architecture & State Management

- Title: Dual-store architecture — HAXStore vs haxcms-site-store
- Date: 2026-05-07
- Context: Understanding the MobX state management boundary between the HAX editor and HAXcms site layer
- Guidance:
  - **HAXStore** (in `hax-body/lib/hax-store.js`) owns **editor state**: active node, edit mode, active gizmo, global preferences, element alignment, tour state. It is the single source of truth for anything related to the in-page editing experience.
  - **haxcms-site-store** (in `haxcms-elements/lib/core/haxcms-site-store.js`) owns **site/CMS state**: manifest, active page/route, site metadata, theme configuration, site-level settings. It is the single source of truth for the site as a navigable, publishable entity.
  - **haxcms-site-editor-ui** acts as the **bridge** between these two stores. It orchestrates the transition from CMS context (navigating pages) to editor context (editing a page) and handles the save flow (editor content → backend API → site manifest update).
  - When the user saves a page, the flow is: hax-body produces content → HAXStore holds the state → site-editor-ui reads from HAXStore and calls the backend API via the site-store's connection settings → backend persists to the page HTML file and updates site.json.
- Rationale: Future agents need to understand this boundary to avoid mixing concerns. HAXStore should never directly know about CMS routing, and site-store should never directly manipulate DOM content.
- Links: `webcomponents/elements/hax-body/lib/hax-store.js`, `webcomponents/elements/haxcms-elements/lib/core/haxcms-site-store.js`, `webcomponents/elements/haxcms-elements/lib/core/haxcms-site-editor-ui.js`
- Candidate: No
- Promoted: rule `d513754d87c145d6a166ec` in RULES.md

- Title: Admin dialog system — organic but consistent pattern
- Date: 2026-05-07
- Context: Understanding how admin dialogs (content, files, SEO, appearance, outline-editor, about) are triggered and structured
- Guidance:
  - Admin dialogs evolved organically but follow a consistent pattern: they can be invoked via a **Merlin program** (super-daemon command) or accessed via the **admin overview panel** in the site editor UI.
  - Each dialog is a separate web component in `haxcms-elements/lib/core/` (e.g., `haxcms-content-admin-dialog.js`, `haxcms-files-admin-dialog.js`, `haxcms-seo-admin-dialog.js`, `haxcms-appearance-admin-dialog.js`, `haxcms-outline-editor-dialog.js`).
  - Dialogs aim to be form-based and consistent in their data flow: render form → user submits → call backend API endpoint → update site state.
  - This is an area identified for potential future refactoring to standardize the triggering mechanism and form-to-API pipeline even further.
- Rationale: When creating or modifying admin dialogs, follow the existing organic pattern (Merlin-invokable + panel-accessible) while keeping form structure consistent. Future standardization efforts should aim to make all dialogs follow an identical event-driven pattern.
- Links: `webcomponents/elements/haxcms-elements/lib/core/haxcms-*-admin-dialog.js`, `webcomponents/elements/haxcms-elements/lib/core/haxcms-site-editor-ui.js`
- Candidate: No
- Decision: kept as a guide, not a rule (2026-10-20)

- Title: Remembered settings: one registry, one shape
- Date: 2026-12-04
- Context: haxtheweb/issues#3454 moved every per-browser HAX setting (about 35, from dark mode to goggles panel positions) out of element-owned localStorage keys into the user-scaffold profile. They had grown with three naming styles, duplicate copies of one choice (dark mode and sound each lived in several places, transcript placement in two elements) and no record of what a value may be.
- Guidance: Register a setting in `HAX_PREFERENCES` with key, group, sync, default and schema before any element writes it; reuse a system key when another element already stores the same meaning; list old keys in `legacy`. Pick `device` when the value only makes sense on this screen or names other people. A `null` default means "no choice yet" and lets an element tell "never chose" from "chose off" (dark mode follows the system until the person picks).
- Rationale: One registry with a declared shape lets My Settings (Saved on this browser) list and clear everything a person has chosen, lets two elements agree on one choice, and gives a backend what it needs to keep a person's settings across devices later (only `sync: "person"`, checked against the same schema) without mixing them into xAPI, which stays the record of what someone did.
- Links: `webcomponents/elements/utils/lib/user-preferences.js`; https://github.com/haxtheweb/webcomponents/pull/1727; https://github.com/haxtheweb/issues/issues/3454
- Candidate: No
- Promoted: rule `ad11e31e-bccf-4569-b61c-c89e6635b6d2` in RULES.md

- Title: User-scaffold — foundational adaptive UX infrastructure
- Date: 2026-05-07
- Context: Understanding the current state and future vision of user-scaffold
- Guidance:
  - **Current usage**: Primarily for recalling prior user interactions and preferences. Used in a few places today (e.g., `HAXCMSSitePalette` persistence in themes like `clean-portfolio-theme` and `journey-theme`).
  - **Foundation being built**: The interaction tracking (short-term memory: delays, interaction counts; long-term memory: localStorage-persisted preferences) is infrastructure for future adaptive UX.
  - **Planned capabilities** (not yet implemented):
    - Hiding welcome messages after the user has seen them
    - Tutorial systems that adapt to user experience level
    - Recalling the state of a failed page save and offering to restore it on next reload
    - Adapting UI complexity based on user's demonstrated proficiency
  - **Architecture**: Singleton pattern via `globalThis.UserScaffold.requestAvailability()`. Uses MobX observables for `stMemory` (short-term, session-scoped), `ltMemory` (long-term, localStorage), `action` (current user action type/architype), and `data` (current action data/value).
  - **Action architypes**: mouse clicks, paste (text/html/base64/url/file), drop, drag, keyboard input. Each action is classified into a type and architype for pattern recognition.
- Rationale: When consuming user-scaffold state in components, use `ltMemory` for persistent user preferences and `stMemory` for session-level behavior tracking. The `active` flag exists to pause tracking when scaffold behavior would conflict with other systems.
- Links: `webcomponents/elements/user-scaffold/user-scaffold.js`
- Candidate: No
- Promoted: rule `01ed665f326941e9888ab1` in RULES.md

- Title: HAXiam multi-tenant auth model
- Date: 2026-05-07
- Context: Understanding how HAXiam layers institutional SSO on top of the base JWT system
- Guidance:
  - **Single-tenant**: Simple username/password authentication generating JWT tokens. One user, one installation, full admin access.
  - **HAXiam (multi-tenant)**: Layers institutional SSO (SAML/CAS/OIDC) on top of the JWT system. Enabled via `config->iam = true`.
  - **Key differences in multi-tenant mode**:
    - Per-user directory isolation (each user gets their own sites directory)
    - Symlink-based site sharing between users (`haxiamAddUserAccess` endpoint creates symlinks between user directories)
    - Path-based user validation (`getIAMTenantUserName()`, `getRequestPathUserName()`) ensuring the authenticated user matches the path being accessed
    - `connectionSettings` endpoint enforces path/user alignment in IAM mode
    - Skeleton directories can be extended via hooks (`haxcms-skeleton-dirs` event) for institutional customization
  - **API impact**: Some endpoints are only available when HAXiam is enabled (e.g., `haxiamAddUserAccess`). The frontend conditionally renders UI based on endpoint presence in `appSettings`.
- Rationale: When modifying API endpoints or auth-related code, always check for the `config->iam` conditional path. HAXiam security requires strict path/user alignment validation.
- Links: `haxcms-php/system/backend/php/lib/Operations.php` (connectionSettings, haxiamAddUserAccess), `haxcms-php/build/es6/node_modules/@haxtheweb/app-hax/lib/v2/HAXIAM_API_SPEC.md`
- Candidate: No
- Promoted: rule `1286150dc8944178aa82ca` in RULES.md

## Site Insights & Reporting

- Title: Site Insights — reports come from site-local x/api
- Date: 2026-10-20
- Context: An entry from 2026-05-07 planned a move from open-apis to site-local `x/api` endpoints. That move has landed.
- Guidance:
  - `haxcms-site-insights.js` loads reports through the `@site/listReports` and `@site/getReportByName` MFR calls, backed by `/x/api/v1/reports` in both `haxcms-nodejs` and `haxcms-php` (reports: overview, content, links, media).
  - Add a new report as a `/x/api/v1/reports/{report}` entry, mirrored in both backends and both specs (see `haxcms/WARP.md`).
  - Reports still missing from the original dashboard plan are tracked in https://github.com/haxtheweb/issues/issues/3167.
- Rationale: Site-local APIs keep insights working without an external service, keep data on-site, and work for static or offline sites.
- Links: `webcomponents/elements/haxcms-elements/lib/core/haxcms-site-insights.js`, `haxcms-nodejs/src/siteRoutes/v1/reports.js`, `haxcms-php/system/backend/php/lib/siteRoutes/v1/reports.php`
- Candidate: No

## Strategic Direction & Adoption

- Title: HAX stays evergreen; long-term support comes from providers
- Date: 2026-12-06
- Context: Deciding a support policy for adopters (Stewardship roadmap, https://github.com/haxtheweb/issues/issues/3470).
- Guidance:
  - Content made since about 2020 keeps working forever; that promise covers the front-end API of authorable elements.
  - The project supports only the latest release. Calendar versions (year.month) use the patch number as the fixes-only channel.
  - The public CDN stays versionless and always serves the latest build; optional frozen paths are for people who must lock for a semester and give up automatic fixes.
  - Long-term support contracts for self-hosted backends come from service providers, backed by the project's patch releases, security advisories and a backport path.
- Rationale: Content is what people can't afford to lose, and it never breaks, so the project can keep moving forward while providers absorb the semester freezes and validation cycles institutions need. Rejected: project-run LTS lines, and a versioned CDN by default.
- Links: https://github.com/haxtheweb/issues/issues/3469, https://github.com/haxtheweb/issues/issues/3470
- Candidate: No

- Title: HAX adoption gaps — strategy lives in the issue queue
- Date: 2026-10-20
- Context: A 2026-05-07 entry ranked ten adoption, community and developer-experience gaps. That is roadmap, not a technical decision, so it moved to the issue queue.
- Guidance: Favor work that makes HAX more discoverable, documentable and extensible over adding new capabilities. The ranked gap list is tracked in https://github.com/haxtheweb/issues/issues/3166.
- Rationale: Strategy changes faster than the technical decisions recorded here, and an issue can be split, assigned and closed.
- Links: https://github.com/haxtheweb/issues/issues/3166, WORLDVIEW.md
- Candidate: No

## Web Components

- Title: Tracking is translucent: visible to the tracked, abstract by default
- Date: 2026-11-18
- Context: Reading the social translucence papers (Erickson and Kellogg, "Social Translucence: An Approach to Designing Systems that Support Social Processes", ACM TOCHI 7(1), 2000; Erickson et al., "Socially Translucent Systems: Social Proxies, Persistent Conversation, and the Design of Babble", CHI 1999; Gilbert, "Designing Social Translucence Over Social Networks", CHI 2012) against HAX's xAPI tracking and the "what's tracked" lens.
- Guidance:
  - Two ideas carry over. First, a system works socially when activity is visible and people know what others can see of them; the papers name "make it evident to each person which of their actions are visible" as an open problem. In HAX that means the person being tracked can see what is recorded about them, not only the editor reviewing a page.
  - Second, translucent is not transparent: publish an abstraction of activity (the neighborhood, not the GPS coordinates), not the raw stream. In HAX that is the single page-completion record built from collapsed "seen" and checkpoint signals, with forgiving thresholds, instead of a statement per scroll position.
  - Not carried over: Gilbert's triad framework (it is about follower graphs, which HAX does not have), his sharing-behavior curve (a loose fit on a self-selected sample) and Babble's interface.
- Rationale: These were already the decisions behind the tracking lens and the collapsed completion record; the papers give them a name and a reason, and the first one exposes a gap (a learner-facing view). The evidence in the papers is thin (the authors' own lab plus short deployments), so they are cited as rationale for a design stance, not as proof.
- Links: RULES.md rules `ea643795-98bc-47fb-bf31-999644a48f77` and `2e0e8483-8e58-4854-b6f9-f28f77aec17b`; tracking lens PR <https://github.com/haxtheweb/webcomponents/pull/1457>
- Candidate: No
- Promoted: rules `ea643795-98bc-47fb-bf31-999644a48f77` and `2e0e8483-8e58-4854-b6f9-f28f77aec17b` in RULES.md

- Title: Example – Prefer globalThis over window
- Date: 2025-09-25
- Context: Align with cross-environment JS standards and our ecosystem rule
- Guidance: Use `globalThis` whenever referencing global scope in components or utilities
- Rationale: Works in Node, browsers, and workers; matches existing rule CEHsAztyfB2vTCwtHGGnbk
- Links: RULES.md (JavaScript Standards)
- Candidate: No

- Title: SSR audit of checklist, reflective nudge and radar chart
- Date: 2026-10-20
- Context: First test cases for the SSR rule. Ran `hax audit ssr` and read the saved server HTML for `bullet-check-list`, `self-reflective-nudge` and `radar-chart` (webcomponents main, using the monorepo `d-d-d`). All three render. Verified in the output: (1) the checklist and the nudge write every checkbox / radio as `checked="false"`, because `.checked=${...}` on a native input is serialized as an attribute and browsers read its presence as on; (2) the checklist's `typeof="oer:LearningComponent"`, set in `firstUpdated`, is missing from the server HTML; (3) the nudge's text comes from light DOM children read in `firstUpdated`, so the server output has an empty nudge region; (4) `radar-chart` has no lifecycle code and its server output holds the full SVG, a text description and a data table. Also verified: published `@haxtheweb/d-d-d` 26.8.0 throws under SSR (`DesignSystemManager` undefined without `document.body`); monorepo main already guards it, so audits need the monorepo copy until it is released. Read from the code, not tested: the nudge creates its `MutationObserver` in `firstUpdated` and disconnects it in `disconnectedCallback`, so it probably stops observing after the element is moved; the checklist reads storage in `willUpdate`, which does run on the server (guarded by `isConnected` and try / catch), so its client first render can differ from the server's.
- Guidance: Fix the checklist and nudge with `?checked` bindings, and move the checklist's `typeof` into the template or authored content. Treat `radar-chart` as the model for a render-derived element. Re-run `hax audit ssr` after each fix.
- Rationale: The first draft of the SSR rule was written from general SSR practice and was wrong in places: the HAXcms shim already supplies `window`, `matchMedia` and observers, and the real hazards are the lifecycle split (only constructor, `willUpdate` and `render` run) and what the shim does not supply (`document.body`, storage, `location`). The bound-attribute bug could only be found by reading actual server output.
- Links: RULES.md (SSR Safety & Enhancement Audit), https://github.com/haxtheweb/create/pull/85, https://github.com/haxtheweb/haxcms-nodejs/tree/main/src/lib/ssr
- Candidate: Yes

- Title: Registry-wide SSR audit and light DOM fallbacks
- Date: 2026-10-21
- Context: Ran `hax audit ssr` over all 595 `wc-registry.json` elements of webcomponents, then fixed what it showed. First pass: 220 rendered, 118 shell, 21 empty, 36 no shadow root, 200 threw. All 200 throws were packages missing from the sandbox (185 of them `mobx`), not element bugs; after installing the pinned versions (and not the latest: `mobx` 7 gives a false "Cannot annotate" error on code written for the pinned 6.13.7) 7 still threw, all from missing packages or registry entries whose packages are legacy `9.0.1` npm dependencies rather than monorepo folders. Final: 345 rendered, 164 shell, 33 empty, 46 no shadow root. Most empty / no-shadow-root elements are utilities (stores, routers, managers). Of the elements an author can place in a page, almost all keep content in slotted light DOM already; `music-player` and `web-baseline-status` held content only in a property and got `progressiveEnhancement` hooks. 18 OER elements set `typeof` in `firstUpdated` and now reflect it. I first reported `video-player`, `a11y-media-player` and `editable-table` as throwing; that was my own render script without the shim, and with the real audit they render fine. What was missing was a link to the video, and the iframe address (`.src` property binding). Reading `nodeToContent` showed the hook output is appended after existing light DOM children, so `count-up` and `image-compare-slider` would stack another copy on each save.
- Guidance: (1) Before calling a throw an element bug, re-run it in the real audit and with the pinned dependency versions; most throws in a bare sandbox are missing packages. (2) On native elements bind attributes, not properties (`?checked`, `src=`, `href=`). (3) For property-only content add a `progressiveEnhancement` hook; make it save once with `saveOptions.wipeSlot` or a `data-prog-fallback` marker removed in `editModeChanged`; keep it out of the rendered slot. (4) Elements that already author their content as light DOM (`editable-table` writes a `<table>` on save) need nothing.
- Rationale: The audit measures server output, so it is accurate about what crawlers and exports get, but it cannot say whether a missing piece matters; reading the element and its HAX save path does. Two of the mistakes made while doing this (installing `mobx` 7, and judging three elements from a script that did not set up the shim) came from not checking the environment before trusting a result.
- Links: RULES.md (SSR Safety & Enhancement Audit), https://github.com/haxtheweb/webcomponents/pull/965, https://github.com/haxtheweb/webcomponents/pull/966, https://github.com/haxtheweb/webcomponents/pull/968, https://github.com/haxtheweb/webcomponents/pull/972, https://github.com/haxtheweb/create/pull/87
- Candidate: Yes

- Title: Meaning channels standard
- Date: 2026-11-10
- Context: Quiz feedback, confirm/deny actions, status chips, outline states and similar UI carry meaning or consequences that some users miss when it rides on one cue (color in grayscale or with a color vision deficiency, hover-only labels for keyboard users, icons without text).
- Guidance: Convey such meaning through five channels: hover/focus label, distinguishable color, focus state, grayscale-safe texture, unique icon. Easily undone edits and navigational or aesthetic controls need only label, focus state and contrast.
- Rationale: With every channel present, losing any one (color, hover, sight of an icon) never removes the meaning.
- Links: RULES.md (Meaning Channels — Meaning and Consequential Decisions Use All Five), https://github.com/haxtheweb/issues/issues/3262
- Candidate: No
- Promoted: rule `8d0c033b-7c96-4c6e-aafc-7dfff8ad9123` in RULES.md

- Title: With or without HAX, work
- Date: 2026-11-11
- Context: A long-standing HAX design principle, written up on The case for HAX microsite but not in praw until now: content produced with the HAX editing system must work without HAX being present. The editor learns how to work with web components and is opt-in; it does not own them. Example: a `video-player` authored in HAX runs unchanged in a stand-alone Codepen.
- Guidance: Give elements a `haxProperties()` HAXSchema and nothing else HAX-specific unless one of the allowed cases applies (blocking events while editing, hard-to-reach editable content, deeper HAX UI hooks). Site-context elements (in-page menu, `smart-collection-list`) are the only ones allowed to need a HAX site. Check an element outside HAX before calling it HAX-capable.
- Rationale: This keeps content portable and editable forever: HTML that renders anywhere, with the editor as one consumer among many. If elements needed HAX to run, every site would be locked to the editor.
- Links: RULES.md (Works With or Without HAX), https://oer.hax.psu.edu/bto108/sites/web-ubiquity/with-or-without-hax-work, https://codepen.io/btopro/pen/XWLKQmY
- Candidate: No
- Promoted: rule `40983ddf-40b7-4a5e-a600-8f9fcb58da83` in RULES.md

## HAXcms

- Title: Waypoints come from Waypoint suppliers, the same shape as Kits and Kit suppliers
- Date: 2026-12-10
- Context: Planning Penn State's publishing host (Polaris) alongside HAXiam showed one host offers several destinations (open, course, private, stage, archive) and that providers like GitHub offer both a backup and a publishing destination.
- Guidance:
  - A **Waypoint** is one destination; a **Waypoint supplier** offers one or more, the way a Kit supplier offers Kits. A supplier serves one file, `/.well-known/waypoint-supplier.json`, with one origin and one sign-in for all its Waypoints. A Waypoint is named `<supplier machineName>#<id>`.
  - **Built-in suppliers** (this computer, Google Drive, Box, GitHub, Surge) ship with HAX as a pack each install turns on; **hosted suppliers** (an institution's own) are found by address. An install such as HAXiam can turn off any supplier or single Waypoint, and its people can't turn them back on.
  - Trust is at the supplier's origin, but anything that adds capability (a new Waypoint, a new method, a weaker take-down, tracking) waits until the person or admin approves the change, like an app asking for more access.
  - Tags shown to people come from declared capabilities (Backup, Launch, Private, Sign-in, Cookieless, Syndicates, Automatic), never from supplier text. "Preferred" comes from the install, never from the supplier.
  - Wiring (which Waypoints a site sends to, and which ones automatically) lives in the Workbench and the site, not the spec. Automatic sending needs `continuous` on the Waypoint.
  - HAXiam handles people, sites and permissions and beams packages to its supplier; the supplier decides how each package is built and where it goes.
- Rationale: One destination per definition kept multiplying near-identical definitions for one host and gave no place for an institution to group, name and control its own. Mirroring Kits keeps one mental model for where a site starts and where it goes. Rejected: an access-mode list inside one Waypoint (separate Waypoints show their own capabilities more plainly); trusting every new Waypoint a certified supplier adds without asking.
- Links: https://github.com/haxtheweb/waypoint-schema/pull/12, https://github.com/haxtheweb/issues/issues/3511, https://github.com/haxtheweb/issues/issues/3512, https://github.com/haxtheweb/issues/issues/3422, hax.cloud/how-hax-fits-together
- Candidate: No

- Title: Page locks guard a page's title and content, not its place
- Date: 2026-12-09
- Context: Deciding what a page lock blocks across haxcms-nodejs, haxcms-php, the CLI and outline-designer (parity work, https://github.com/haxtheweb/issues/issues/3292). Revised after the dev E2E run found a bulk save could move a locked page that a single move could not.
- Guidance:
  - A lock guards the page's title and content: renaming it, saving its content, and changing its other page details (tags, published, slug, icon and the like) are refused with 423 until it is unlocked.
  - A locked page can still move, the same way everywhere: a single `moveUp`, `moveDown`, `indent`, `outdent` or `setParent`, a bulk save (`saveOutline`), and outline-designer's menu, drag and Alt+arrow moves. Its slug and updated date follow the move like any page's; its title, content and lock stay.
  - A single delete of a locked page is refused with 423, and outline-designer does not offer it. A bulk save may still delete it.
- Rationale: The lock protects what someone wrote. Where a page sits is site structure, which the outline designer must stay able to change in one save, and a single move and a bulk move must agree. Rejected: a pure lock that blocks every operation, which would make bulk outline saves fail on any site with a locked page; and a lock that refuses single moves while bulk saves allow them, which made the same move succeed or fail depending on the door it came through.
- Links: https://github.com/haxtheweb/issues/issues/3292, https://github.com/haxtheweb/haxcms-php/pull/986, https://github.com/haxtheweb/haxcms-nodejs/pull/472, https://github.com/haxtheweb/webcomponents/pull/1807, `haxcms/WARP.md`
- Candidate: No

- Title: One slug rule, and slugs change only when they have to
- Date: 2026-12-06
- Context: Slugs, titles and file names differed between the backends and the CLI.
- Guidance:
  - The canonical slug rule is haxcms-php's: keep Unicode letters, trim leading and trailing separators. Both backends and the CLI follow it.
  - An outline save regenerates a page's slug only when its title or parent changes, so untouched pages keep hand-set slugs.
  - When a parent is deleted, its children move up one level into its place and their slugs are recomputed for where they land.
  - Page titles are trimmed everywhere; a null or blank title becomes the default new page title ("New page").
  - In uploaded file names, spaces become dashes (haxcms-nodejs's rule; haxcms-php changed to match).
- Rationale: Identical operations must produce identical sites on every surface (minus uuids and timing), and URLs people have shared should not move unless the page itself moved or was renamed. Rejected: regenerating every slug on each outline save.
- Links: https://github.com/haxtheweb/issues/issues/3292
- Candidate: No

- Title: Deleted pages go to a trash folder that is not served
- Date: 2026-12-06
- Context: Deleted pages were either left in `pages/` or removed for good.
- Guidance: Move a deleted page to a trash folder outside the served site root, CMS-style; the working location is `_config/trash/<site-id>/`, next to `_config/tmp`. Restore copies the page back to its previous place without reverting git commits. Needs a UI to view and restore trash items, and new endpoints in both OpenAPI specs.
- Rationale: Deleting should be recoverable without exposing deleted content to visitors. Rejected: leaving deleted pages in `pages/` (still reachable) and hard deletes (not recoverable).
- Links: `haxcms/WARP.md` (both backends and both specs change together)
- Candidate: No

- Title: Page body saves filter platform elements; imports use the allow-list
- Date: 2026-12-06
- Context: How strictly page content is sanitized on save and on import.
- Guidance: On a page content save, filter out only the HAX platform elements that could break operations; there is no strict allowed-tag list on every save. Content imports may only bring in tags from the list of what can appear in a page body.
- Rationale: Authors keep everything the editor can produce, while saves cannot smuggle in elements that break the system, and imported content from outside is held to the stricter list. Rejected: a strict allow-list on every save, and a script CSP on haxcms-php site pages.
- Links: RULES.md (HAX-capable content rules)
- Candidate: No

- Title: Site menu depth cap is 10 levels
- Date: 2026-12-06
- Context: The outline allowed 5 levels of nesting.
- Guidance: Cap site menu depth at 10 levels. A page with no menu row gets Outline Actions offered on the page itself.
- Rationale: Drupal allowed 9; a cap around 10 only exists to stop unlimited nesting, not to shape how people structure sites. Rejected: unlimited nesting.
- Links: https://github.com/haxtheweb/issues/issues/3292
- Candidate: No

- Title: Example – Keep metadata.site.name aligned
- Date: 2025-09-25
- Context: BasePath and routing inconsistencies traced to incorrect site name
- Guidance: Ensure metadata.site.name exactly matches the site folder name
- Rationale: Prevents basePath issues in some deployment scenarios
- Links: RULES.md (HAXcms Site Metadata)
- Candidate: No

## Design System (DDD & SimpleColors)

- Title: DDD `data-palette` (site palettes) vs `data-primary` / `data-accent` (single colors)
- Date: 2026-02-17
- Context: Theme development for HAXcms themes (`clean-portfolio-theme`, `journey-theme`) uses `data-palette` to switch multi-color palettes. Initial analysis focused on `data-primary` / `data-accent`, which control only `--ddd-theme-primary` / `--ddd-theme-accent` (single-color theming), not full palettes.
- Guidance:
  - Use `data-primary` / `data-accent` when you need a single primary/accent color for an element (sets `--ddd-theme-primary` / `--ddd-theme-accent`).
  - Use `data-palette` when you need a coordinated multi-color palette for a whole region/site.
  - Ensure the CSS that defines palette variables is applied in a scope that can match the element carrying the `data-palette` attribute.
    - `DDDPaletteStyles` uses selectors like `[data-palette="3"] { ... }` (NOT `:host([data-palette="3"])`). This means it must exist in a stylesheet that can match the actual DOM element with `data-palette` (typically the global document stylesheet), otherwise palette switching may appear to do nothing.
  - If a theme wants deterministic palette switching, prefer one of:
    - Extend `DDDSuper(...)` so DDD (including palettes) is registered via `DesignSystemManager` at the document level.
    - Or inject the palette styles into the global theme stylesheet (via `HAXCMSGlobalStyleSheetContent()`), rather than relying on shadow-scoped styles.
- Rationale:
  - In DDD, `DDDPaletteStyles` defines `--ddd-palette-color-1` through `--ddd-palette-color-7` and changes them based on `[data-palette]`.
  - Palettes currently defined in `DDDPaletteStyles` (name / number):
    - `wisdom-walk-green` / `0` (default)
    - `very-violent-red` / `1`
    - `beetles-yellow` / `2`
    - `offbrand-nittany-blue` / `3`
    - `boring-blue-gray` / `4`
    - `monotone` / `5`
    - `salmon-season` / `6`
    - `tweedle-dee` / `7`
  - Application notes (as of 2026-02-17):
    - `clean-portfolio-theme`
      - Reflects `dataPalette` to `data-palette`, persists `HAXCMSSitePalette` via `user-scaffold`.
      - Extends `DDDSuper(HAXCMSLitElementTheme)` and includes `DDDAllStyles` in global theme stylesheet; palette selectors match and update `--ddd-palette-color-*`.
      - Maps `--ddd-palette-color-*` → `--ddd-palette-*` and then defines `--ddd-lightDark-*` helper vars used throughout its CSS.
      - Cycles palettes `0..6` (does not reach palette `7`).
    - `journey-theme`
      - Reflects `dataPalette` to `data-palette`, persists `HAXCMSSitePalette` via `user-scaffold`.
      - Includes `DDDAllStyles` in `static styles` (shadow scope). Because `DDDPaletteStyles` is written as `[data-palette="..."]` selectors, shadow-scoped inclusion alone does not guarantee it can match the host element; palettes may only work if DDD palette styles are also present globally.
      - Only maps two variables: `--ddd-palette-1` from `--ddd-palette-color-1` and `--ddd-palette-2` from `--ddd-palette-color-6`.
      - Cycles palettes `0..5` (does not reach palettes `6` or `7`).
- Links:
  - `webcomponents/elements/d-d-d/lib/DDDStyles.js` (`DDDPaletteStyles`)
  - `webcomponents/elements/clean-portfolio-theme/clean-portfolio-theme.js` (`dataPalette`, `togglePalette`, palette var mapping)
  - `webcomponents/elements/journey-theme/journey-theme.js` (`dataPalette`, `togglePalette`, palette var mapping)
  - `webcomponents/elements/haxcms-elements/lib/core/HAXCMSLitElementTheme.js` (global theme stylesheet injection via `HAXCMSGlobalStyleSheetContent()`)
- Candidate: No
- Promoted: rule `447f8d9bc5484749b1188e` in RULES.md

- Title: Example – Prefer DDD tokens; use SimpleColors sparingly
- Date: 2025-09-25
- Context: Migrating components to DDD while retaining shade coverage
- Guidance: Use DDD tokens for spacing/typography/colors; use SimpleColors only when DDD lacks required shade
- Rationale: Aligns with primary design system while acknowledging gaps
- Links: RULES.md (Design System Standards)
- Candidate: No

## Build & Workflow

- Title: Example – Optional chaining allowed (Polymer ban retired)
- Date: 2026-12-02 (replaces the 2025-09-25 ban)
- Context: The Polymer build is gone; releases build with esbuild
- Guidance: Optional chaining (`?.`) and nullish coalescing (`??`) are fine across HAX
- Rationale: The parser that broke on this syntax is no longer in the toolchain
- Links: RULES.md (JavaScript Standards)
- Candidate: No
- Superseded: 2026-12-02. The Polymer build was replaced by esbuild (https://github.com/haxtheweb/issues/issues/994), which handles `?.` natively at the release target, so the webcomponents rule was retired.

- Title: Adopting Modern Web Guidance (MWG) 1.0 without letting it override HAX
- Date: 2026-11-10
- Context: Chrome released MWG 1.0 (https://developer.chrome.com/blog/modern-web-guidance-v1), agent skills with Baseline data. Its default treats only Baseline Widely available as safe, and its security guides (strict CSP, restricted outbound connections) point at HAX non-starters (breaking authored `http` links, blocking iframing of site pages).
- Guidance: Use MWG as advice only: an advisory review folded into the existing Claude review pass, and a Sunday `legacy-scan` hint list. HAX rules win (`f54de8cb-0b65-4f50-98e6-43e8c2ebc4c7`); browser support is stated in Baseline terms (`4e0800ef-32ff-42dc-83f0-bbb953d97554`); run the exact npm version in `skills-lock.json` with `DISABLE_TELEMETRY=1` (`d2a1207c-b6d1-4cd6-9930-bd21b29a516c`). Take MWG's eval method for praw itself (`09255ba6-e67a-44ce-b8cb-f0d5e80f97ab`).
- Rationale: The npm package bundles the guide corpus, so the npm version is the real pin; `--skill-version` only tags telemetry. Without a stated policy, agents add fallbacks HAX doesn't need. Rules were kept short because the global rules block is already over its token target; the new globals add about 440 tokens and the browser policy is webcomponents-scoped.
- Links: https://github.com/haxtheweb/issues/issues/3298, webcomponents/MODERN-WEB-GUIDANCE.md, scripts/eval-coverage.js
- Candidate: No

- Title: Only suggest dependencies the backends can ship
- Date: 2026-11-11
- Context: Scoping a non-AI spell check audit for the backends, an agent offered Hunspell dictionaries for many languages with a "check licenses per language" caveat. Most of those (German, French, Italian, Czech, Hebrew and others) are GPL, AGPL or MPL and cannot ship in Apache-2.0 haxcms-nodejs or haxcms-php.
- Guidance: Filter options by license before suggesting them (`00413a27-a2a8-466c-b08e-c60f7fc7837d`). Permissive licenses and unmodified, replaceable LGPL are in; everything else is left out rather than caveated.
- Rationale: A caveated option still gets designed around, and the PR-time dependency license check would block it later anyway. Filtering at suggestion time saves the rework.
- Links: RULES.md (Suggest Only What the Backends Can Ship)
- Candidate: No

## Documentation & Authoring

- Title: Example – Author with HAX-capable elements
- Date: 2025-09-25
- Context: Ensuring content can be edited with HAX and demoed consistently
- Guidance: Use elements with HAXSchema; consider demoSchema for demos and examples
- Rationale: Guarantees editor compatibility and consistent UX
- Links: RULES.md (HAX Content Authoring)
- Candidate: No
