# Web Components Development Rules

Scoped rules for HAX web-component development in the `webcomponents` monorepo (`elements/` directory). This file is read when editing webcomponents-path files. Authoritative rule records (with Rule IDs + Scope) live in `RULES.md`; the triggers below point at them.

## Scoped rules (triggers — full text in RULES.md)
- **Web Component Registry** (`69qEidWQwmAfq9eWziwMLn`) — `wc-registry.json` is built by the ubiquity script and drives the magic-script hydration. (Never run the ubiquity script — see global rule `SSy9vkx…`.)
- **Web Component Scaffolding** (`E9Zioqke3Y0gdnWB08XQn8`) — all new elements must be scaffolded with `hax webcomponent`; never create element dirs/files manually.
- **Element Docs Setup** (`f3c7716773784e8f94254a`) — never pass `--no-docs` to `hax webcomponent` in the monorepo; rebuild an element after changing its API so `lib/<tag>.docs.json` stays current.
- **HAX Schema Capability** (`rVsCTSDjae8lRmsJmPO3Mk`) — elements implement `haxProperties` (HAXSchema); use `demoSchema` for valid demos.
- **DDD Usage Audit** (`MT6HPJ9BDhA13jwSXjcmeA`) — when working on a component, audit DDD token usage. (Token reference: `design-system/WARP.md`.)
- *(Building or changing an admin surface — site admin, outline-designer, system admin, editor chrome? Use HAX UI, design-system rule `1992902d74844c908ab446`.)*
- **Accessibility Audits** (`7CPveFErpSF0aZ8tKqxw0Y`) — when working on a component, audit for a11y enhancements without assuming issues exist.
- **Color Vision — Opposing Actions Read Apart Without Color** (`13a03330-483e-404e-9e48-b0d9f16432d3`) — accept/dismiss, keep/delete and on/off must differ by 3:1 luminance or a non-color cue (fill weight, the danger hatch, a bar/border/knob); declare new pairs in `scripts/vision-pairs.json` and run `yarn lint:vision` (part of `yarn precheck`).
- **Meaning Channels — Meaning and Consequential Decisions Use All Five** (`8d0c033b-7c96-4c6e-aafc-7dfff8ad9123`) — quiz feedback, confirm/deny, validation, status chips, outline states, diffs, chart series, progress and reading flags carry meaning through a hover/focus label, a distinguishable color (green correct, purple incorrect), a focus state, a grayscale-safe texture and a unique icon; easily undone edits and navigational/aesthetic controls need only label, focus state and contrast; checked in review and by a11y checks where automatable.
- **Status Roles — One Meaning per Color and per Line Style** (`2661bdda-faa0-4c95-9a21-1bb8733966c1`) — red is destructive or error only, green is correct/saved/done, purple is incorrect only (no purple "done"; GitHub issue/PR state in HAX is icon + word on a neutral pill, not GitHub purple); answer lines: solid plain/correct, dotted incorrect, double revealed (at `--ddd-status-revealed-width`), dashed not available; a new state never reuses another meaning's line; the DDD token test enforces unique lines.
- **Dark Mode and Reduced Motion** (`34ef39a0-b970-43ba-b68a-251f99d64424`) — colors an element sets change in dark mode (DDD tokens, `light-dark()`, `prefers-color-scheme`); no animation or transition over 10ms under `prefers-reduced-motion: reduce`. Enforced by the `dark-motion` check.
- **JavaScript — globalThis** (`CEHsAztyfB2vTCwtHGGnbk`) — use `globalThis`, not `window`.
- **i18n — Locale URLs Name the Shipped English File** (`47905658-f1c9-448d-99e5-9e933bdc6990`) — `localesPath: new URL("./locales/<tag>.en.json", import.meta.url).href + "/../"`; never the `locales/` folder, an uncommitted language file or a `${...}` file name (bundlers fail). Checked by `yarn lint:locale-urls` (part of `yarn precheck`).
- **Shadow-Boundary ARIA References** (`410c4334-a186-4356-9584-0796e5d2bc2d`) — `id`-based `aria-labelledby`/`describedby`/`controls` and `<label for>` never cross a shadow boundary (silently ignored); keep control and label in one tree, or set `ariaLabelledByElements` & co., which resolve outward only and need feature detection; use `delegatesFocus: true` when one inner control owns the semantics, `tabindex="0"` on the host when the host is the control, never both.
- **Browser Support Policy — Baseline** (`4e0800ef-32ff-42dc-83f0-bbb953d97554`) — current and previous evergreen browsers: Widely available freely, Newly available behind feature detection with a working plain path, no polyfills; `baseline-js` lint is the PR-time check.
- **HAX Rules Win Over Modern Web Guidance** (`f54de8cb-0b65-4f50-98e6-43e8c2ebc4c7`) — when MWG or other outside guidance conflicts (`?.`, `globalThis`, explicit `.js` imports, native `confirm()`/`prompt()`, `http` links, `frame-ancestors`, DDD tokens, authorable-element API), HAX wins; see [`MODERN-WEB-GUIDANCE.md`](MODERN-WEB-GUIDANCE.md).
- **HAX Content Authoring** (`eis0l9w9l2jG1COFySmvdT`) — when writing HAX site content, use HAX-capable tags from the registry; leverage DDD attributes for heading/paragraph offset.
- **a11y-collapse heading-button** (`WQoGOB824VGW5HECMh08ew`) — set `heading-button` on `<a11y-collapse>` so the whole heading bar is clickable.
- **SSR Safety & Enhancement Audit** (`1b8b8a93-0458-41f9-85a4-ba8d16923765`) — when creating or working on a component or theme, audit for SSR (Lit SSR + inert shim) and run `hax audit ssr`. The server runs only the constructor, `willUpdate` and `render`: keep them free of `document.body` / storage / `location` / layout, put browser-only work in `connectedCallback` / `firstUpdated`, bind native element state and addresses as attributes (`?checked`, `src=`, `href=`), not properties (`.checked`, `.src`), keep crawler-needed attributes out of `firstUpdated`, prefer a deterministic `render()` (randomness is allowed when it is the feature: pick on interaction, e.g. `x/random`, or client-side), make the first render meaningful without JS (a `progressiveEnhancement` hook for property-only content, saved once).
- **Educational Content — OER Schema** (`c3XjsqFbCmoA3cxsooNyxG`) — educational elements should apply OER Schema metadata. Audit with `oerschema-audit`; find missing schema with `oerschema-integration-finder`.
- **Tracking Is Visible to the Person Tracked** (`ea643795-98bc-47fb-bf31-999644a48f77`) — anything that records what a person does (xAPI, completion, progress, presence) lets that person see what is recorded about them and what counts; an editor-only lens is not enough; new tracking shows up in that view in the same PR.
- **Tracking Records the Outcome, Not the Stream** (`2e0e8483-8e58-4854-b6f9-f28f77aec17b`) — collapse scroll, visibility and checkpoint signals into one outcome record in the client; nothing re-fires once complete or twice per visit; thresholds forgive (about 80%); a new statement type names what reads it.
- **Testing — Use the Repo's Own Runner Config** (`646fc5cf-6f1f-47e0-b48c-c54544cda490`) — run tests with the repo's `web-test-runner.config.mjs`, never a stripped-down config.
- **Testing — Poll, Don't Sleep** (`932f6cd4-90a9-451c-98af-4fb577007f9d`) — poll for the condition with a bounded timeout instead of fixed sleeps in tests/e2e.
- **Async Results Must Not Overwrite Newer State** (`35309388-b7be-40ca-88a9-539fe1dd4b0d`) — async lookups must not overwrite a property set while they were pending.
- **Never Rely on querySelectorAll Across Elements That May Stub It** (`896ecfa1-8965-4c06-a3ab-31c7e7eb28bf`) — shared helpers use `Element.prototype.querySelectorAll.call(el, sel)` or walk `children` (elements like `video-player` stub `querySelectorAll`); tests assert the node is actually found/removed.
- **Memory — Nothing Outlives a Removed Element** (`8e6a9af3-0301-4c48-b75f-fcff2fc928e6`) — no `autorun`/`reaction` in constructors, dispose `__disposer` on disconnect, unregister from responsive-utility, parse throwaway markup in an inert document; `haxtheweb-leaks/*` lint rules, `yarn test:leaks` (runtime check against `scripts/leak-check.baseline.json`).
- **Perf Check Before Core Front-End PRs** (`13166db2-909f-4a34-87d1-1b697834eb4b`) — run haxcms-nodejs `npm run perf:memory -- --short` against the monorepo on master and the branch before PRs touching haxcms-elements core, menu, i18n or themes; report moved numbers.
- **New Themes Ship With the Editor Demo Link** (`8369fe15-5bae-4fb0-9f49-ca30193a6569`) — a PR that adds or reworks a HAXcms theme links `<vercel-preview>/elements/haxcms-elements/demo/index.html?theme=<theme-tag>` (PR body and reply) so the theme is reviewed with real site content and edit mode.
- **Test IDs Are a Contract With Scripts** (`85995bb2-6ec9-4b0a-a317-9893d36c90c2`) — scripts find controls by role first; controls without a stable name, repeats and drag targets get a `data-testid` named `<element>-<control>`, only inside shadow DOM and admin UI, never on an authorable element; renaming one updates its scripts in the same PR.
- **Outline Designer Changes Run the Fuzzer** (`0cf20bb0-0afa-4c6a-9100-e76f76a5cc1a`) — run haxcms-nodejs `npm run fuzz:outline` against the monorepo before PRs touching outline-designer, the outline save path or `saveOutline`; no unexplained failure merges.
- **Monorepo Dependency Verification** (`4a7c9e2b-8d5f-4e1a-9c3b-7f2e6d5a4b3c`) — any new import/reference must be declared in the element's `package.json`.

## Component structure & standards
- **DDD integration**: `import "@haxtheweb/d-d-d/d-d-d.js"`; extend `DDD` directly (never `DDD(LitElement)`); with mixins, `DDD` is the base class (`class MyEl extends SomeMixin(DDD) {}`). Use `ddd-` CSS custom properties for spacing, colors, typography. Use DDD icon-sizing variables for icon height/width.
- **SimpleColors**: legacy; use only where DDD lacks a needed color shade. Prefer DDD.
- **JS architecture**: pure JavaScript + LitElement, NO TypeScript. Import pre-compiled `/dist/` for any TS-origin libraries. Single quotes, avoid semicolons, ES modules, `globalThis`; modern syntax such as optional chaining (`?.`) and nullish coalescing (`??`) is fine now that the Polymer build is gone.
- **File organization**: `elements/component-name/` with `package.json`, component files, demo. `component-name.js` for the main file. Remove legacy SCSS — use CSS-in-JS.
- **Documentation**: JSDoc all public methods; document CSS custom properties; include a11y/keyboard notes in README. (Use the `hax-webcomponent-documentation-writer` skill to generate/maintain READMEs from `custom-elements.json` + `haxProperties`.)

## Component audits (when working on a component)
1. **DDD Design System**: verify token usage (see `design-system/WARP.md`).
2. **HAX Schema**: complete + accurate `haxProperties` / `demoSchema`.
3. **Accessibility**: ARIA, keyboard nav, semantic markup, focus management.
4. **Dark mode**: verify dark-mode compliance when auditing DDD usage.
5. **Dependencies**: minimal external deps; declared in `package.json`.

## Workflow
- Run `yarn run build` after changes to components inheriting `HAXCMSLitElement` (regenerates `custom-elements.json`; never hand-edit it).
- Do not run a build at the top of the monorepo. Do not prompt for traditional build commands.
- Use the local `hax` CLI checkout, not `npx`.

## Educational components
Apply OER Schema metadata; include pedagogically meaningful defaults; structure content to support learning objectives; consider a11y from an equity perspective.

- **Stores**: `HAXStore` owns editor state, `haxcms-site-store` owns site state; only `haxcms-site-editor-ui` bridges them (rule `d513754d…`).
- **Adaptive state**: adaptive user state goes through `user-scaffold` (`stMemory` session, honor `active`) (rule `01ed665f…`); remembered settings follow the next rule.
- **Remembered settings** (`ad11e31e-bccf-4569-b61c-c89e6635b6d2`): register every setting in `HAX_PREFERENCES` (`@haxtheweb/utils/lib/user-preferences.js`) with key `<tag-or-system>.<camelCase>`, group, sync (`person` | `device`), default and schema; read/write only through that module; one system key per shared meaning; old keys in `legacy`; never a setting in xAPI.

---
*Scoped to webcomponents. Full rule registry + IDs: `RULES.md`. Always-on global rules (no ubiquity, no build prompts, AI guardrails, etc.) apply in addition.*
