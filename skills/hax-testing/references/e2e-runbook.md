# HAXcms end-to-end runbook

The feature matrix for checking that HAXcms works as a person uses it, on every surface it ships on.
Use it before a release, after a batch of PRs lands, or whenever someone asks "is everything still
working". It started from the #3508 runs (https://github.com/haxtheweb/issues/issues/3508); add rows
as features land.

Three layers cover a row, from cheapest to dearest:

1. **Automated e2e**: the haxcms-nodejs suite (`test/e2e/*.e2e.test.cjs`, blocks PRs) and the
   haxcms-php suite, which runs the same spec files (copies kept in step; the backend differences
   live in `helpers/flows.cjs`), on DDEV nightly or against any server. A row's **Spec** column
   names its test.
2. **Agent pass**: an agent drives a real browser through the rows with no spec, on each surface.
3. **Person**: UX judgment, and anything that needs a real sign-in an agent may not enter.

**Critical** rows change or could lose site data. They should all become automated specs in both
backends (see "Moving rows into automation"). Until they are, run them by hand every pass.

## Surfaces

| Code | Surface | Notes |
|---|---|---|
| N | haxcms-nodejs, single user | Sites live under `/_sites/<name>/`. The only surface with no sign-in of its own once logged in. |
| P | haxcms-php, single user (DDEV `https://haxcms.ddev.site/`) | Sites under `/sites/<name>/`. |
| I | haxcms-php behind HAXiam (multi-user, e.g. a dev deploy) | System Settings is blocked, so Extend, Media and Status rows can't run here. Revisions carry the HAX user as author. `sharedUserScope` is on. |
| B | haxcms-browser (browser.hax.cloud) | In-browser runtime; add rows here as they are checked. |
| S | A published static site (site:build-static output) | Visitors only; no editor. |

Test against the latest `main` of each repo, never a published npm version. Before a pass, check
which front-end build the surface serves: a CDN copy can lag the backend (compare a known new string
in the served file).

## How to run a pass

1. Name test data so it can't be mistaken for real work: sites `manualclaude<MMDD>` (add a letter for a
   second run the same day), pages "Rerun page", files `rerun-*.png`. Never start a site's name with
   `e2e`: that prefix belongs to the automated suite, and on an install the suite shares (haxcms-php)
   every spec starts by deleting the sites that carry it.
2. Before touching shared settings, note them (plugins on, Media values) and put them back afterwards.
   Never save a setting only to test its form; read the warning instead.
3. Clean up by **archiving** test sites, never deleting. Archive every site you created, including
   ones a mis-click created.
4. On each row, run the standard checks below as well as the row's own expected result.
5. Record each row as pass, fail (with what you saw) or not run (with why). File failures in
   https://github.com/haxtheweb/issues, one issue per pass with a checklist, and link the PRs that fix
   them.

### Standard checks (every row)

- **No console errors** and **no failed requests** other than ones the row expects. A 401 followed by a
  refresh counts as a failure; so does the same list request sent twice for one action.
- **Messages**: the toast, dialog or inline text says what happened in plain words, appears once,
  and matches across N, P and I. Quote it in the result.
- **Keyboard**: every control in the row's UI is reachable and usable with the keyboard; focus is
  visible and returns somewhere sensible when a dialog closes.
- **Accessibility scan**: axe on the row's main surface (the e2e helpers have `a11y.cjs`), no new
  serious or critical findings. The page check (dashboard card menu, "Run page check") covers site
  content; read its theme contrast and heading results.
- **Dark and light mode**, and a **phone width (390px)** pass on the row's UI.
- **Parity**: the same steps give the same result on N and P (and I where the row applies). A
  difference is a bug in one backend unless "Known differences" lists it.

## The matrix

Columns: **ID**, **What to do**, **Expected**, **Surfaces**, **Spec** (the haxcms-nodejs e2e test that
covers it, with the part it covers when that is only some; "none" when no spec does), **Pri** (C =
critical, H = high, M = normal). An API-only spec still leaves the UI to a pass.

### A. Sign-in and session

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| A1 | Log in with the two-step form | Dashboard loads; login form passes axe | N P | `login` | H |
| A2 | Wrong password | Error shown in the form, no lockout message before the limit | N P | `invalid-login` | H |
| A3 | Reload the dashboard while logged in | One connection test, then list calls **with** a token: no 401s, no second refresh (#3508) | N P I | none | H |
| A4 | Leave a tab idle past the token lifetime, then act | The action succeeds after a silent refresh; no login prompt | N P I | none | H |
| A5 | Log out | Back to the login state; site URLs need sign-in again | N P | `logout` | H |
| A6 | Default credentials still set (`admin` / `admin`) | HAXcms does not start, and says how to fix it or bypass it. The haxcms-php installer sets its own password, so P has no such block | N | none | M |
| A7 | Visitor (not logged in) opens a site and an admin URL | Site reads; admin and writes refuse (the spec covers anonymous writes only) | N P | `access-control` | H |
| A8 | My Settings, Sign-in: add a passkey, then change something HAX asks about again (the password, a passkey) | HAX asks for the passkey instead of the password; signing in still takes the password or a one-time link (signing in with a passkey is a later phase of #3505); changing how you sign in asks for a fresh sign-in first; the list asks the server once when it opens (#3596 W6) | N P | none | H |
| A9 | Mail (System settings): send a test, confirm an address, ask for a sign-in link | The mail arrives; the link works once and is refused the second time | N P | none | H |

### B. Workbench (dashboard)

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| B1 | Load the dashboard | Kits first, "Continue building…" cards, "All ways to start"; each list API called once | N P I | none | H |
| B2 | Search and sort sites | Results narrow as you type; sort toggles | N P I | `dashboard-search` | M |
| B3 | Two sites with the same title | Cards show "Title (machine-name)" | N P I | none | M |
| B4 | Card menu: open, then run an action or switch cards | Menu closes on the action and when the card changes (#3508) | N P I | none | M |
| B5 | Card menu: Run page check | Opens the site's Accessibility report; the card status updates | N P I | none | H |
| B6 | Notification bell | The heading and its count agree with the list under it; a dismissed notice stays gone after reload; What's New and tips show | N P I | none | M |
| B7 | Getting started tour | Five stops, shown once per person, reopenable from Merlin | N P I | none | M |
| B8 | User menu: My Settings | Character, Language, Sign-in, Privacy and Saved on this browser; each change ends in an inline "Saved: …" line, Language included; Clear works | N P I | none | M |
| B9 | Goggles / "Search and commands" (Merlin) | Opens a named dialog; commands run; Community: Report opens the goggles report form | N P I | none | M |

### C. Sites: create, copy, archive, download

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| C1 | Create from a Kit card (e.g. Blog) | "Site Created Successfully!"; card appears; description is the skeleton's, not "<type> <structure>" (#3508) | N P I | `create-site` | C |
| C2 | Create from a Kit with questions | The dialog asks the Kit's questions; the answers show up in the new site. No installed Kit asks questions yet, so this row can't be run in the UI: the `kit-questions` spec covers it by adding a Kit with questions to its own install (N and P). Mark it "covered by spec" in a pass, not as a failure | N P I | `kit-questions` | C |
| C3 | Create the blank Kit; `?use-case=blank-site` link | Opens the blank Kit dialog; site has one page | N P I | none | H |
| C4 | Create from a template | Site matches the template | N P | `create-from-template` | H |
| C5 | Copy (clone) a site | The confirm names the copy; new site "<title> (copy)" with the same pages and files, created now; site config comes along, private scopes stay behind | N P I | `clone-site` | C |
| C6 | Archive, then view Archived | "Archive <name>?" confirm; card leaves Active; the last archived site leaves the dashboard cleanly | N P I | `archive-site` | C |
| C7 | Download an archived site without restoring | A zip downloads; the site stays archived | N P I | none | H |
| C8 | Restore an archived site | Back in Active, content intact | N P I | `restore-site` | C |
| C9 | Download a site (job) | The job shows in the bell; the zip arrives when it finishes | N P I | none | H |
| C10 | Remix lineage | Lineage records a remix: it comes with a remixed Kit file or a site zip that carries one. A plain Copy, and a site made from a Kit that ships with HAX, record none. The attribution notice is opt-in: it shows only after it is turned on, and links only http(s) | N P | none | M |
| C11 | Kit sweep: make a site from every shipped Kit | Each creates with no console errors; its pages fit a 390px wide screen without scrolling sideways; its images and links work signed out | N P | none | H |

### D. Editing a page

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| D1 | Edit text, Save | The saved file has the edit; the page shows it after the save (watch for the old text showing during a slow save) | N P I | `edit-content` | C |
| D2 | Cancel an edit | Content returns to the saved version | N P | `cancel-edit` | C |
| D3 | Add a block from the tray; insert an image | Block saved; image renders | N P | `add-block`, `insert-image` | H |
| D4 | Close the tab with unsaved edits, come back | The draft is offered with a resume button; a **blank** page is not offered (#3508) | N P I | `page-drafts` | C |
| D5 | Press Save while offline / the API drops | The unsaved copy is kept; reconnect message; saving later works | N P | `page-drafts` | C |
| D6 | Page break and page details | Content with several page breaks saves as separate pages (spec); title kept on a title-less page break; Page details form groups status controls | N P | `page-break-split` (split only) | H |
| D7 | Drop a file on the page | An image goes straight in as an image, no question (the everyday case). Any other file that more than one block fits asks "What should this file become?" right where it landed; "Always do this" is remembered per file type (My Settings) | N P I | none | H |
| D7b | Drop a zip, a CSV and two files at once | A zip becomes a link of its own that shows the file's name; a CSV offers a table; every file of a multiple drop uploads (#3596 T1, M3) | N P | none | H |
| D8 | Drop images on an image | Two images dropped on an image offer "Add them below" or "Make a gallery"; there is no replace | N P | none | M |
| D9 | Files in the tray; Templates tab | Files tab uploads go to the library and the list refreshes; Templates tab has an empty state | N P | `files-phase2` | M |
| D10 | Save as template; use it | The template carries its files; refuses the "user" scope on HAXiam | N P I | `save-template` | H |
| D11 | Question elements | Answer attributes survive save and reload (spec); answers check; revealed answers styled | N P | `question-element` | M |
| D12 | In-place editing in a theme (site title, logo, tags, author, license) | Each field saves on its own; the theme shows the new value before Save finishes | N P I | none | H |
| D13 | Editor welcome on a person's first site | Opens on its own once per person (on their first site), not again on their next site; reopenable from Search and commands; "Don't show this welcome again" sticks | N P I | none | M |

### E. Structure (outline-designer) and page management

All Critical: outline-designer writes many pages at once. Check site.json after each save, not only
the screen.

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| E1 | Add a page at the top, save | "Save outline changes?" lists "1 new page will be created"; the new page has order 0 and top-level pages move down one; no order below 0 (#3508) | N P I | `outline-ops` | C |
| E2 | Rename a page, save | Only that page changes; its slug follows the new title; history shows "Renamed", not "Moved" or "Published" | N P I | `outline-ops` | C |
| E3 | Move, indent, outdent | Children move with the parent; depth stops at 10 for a new page, a bulk create (#3520) and an outline save | N P | `outline-ops`, `outline-fuzz`, `outline-depth` | C |
| E4 | Delete a parent | One press stages the delete and shows an Undo bar; the save question confirms it. Only that page goes; sub-pages move up | N P | `outline-fuzz` (random deletes) | C |
| E5 | Trash: restore a deleted page | Page and content come back | N P I | `page-recovery` | C |
| E6 | Locked page | Content and title can't change; the page can still move; in the editor Edit is disabled and Unlock page takes its place | N P | `page-recovery` (API), `page-lock` (editor) | C |
| E7 | Untouched pages keep their slugs and file paths across a save | Unchanged | N P | `outline-ops` | C |
| E8 | Import structure (HTML page, docx) | Pages created; a docx's images saved to the page | N P | `outline-import`, `import-html-page` | C |
| E9 | Page management from the editor (new, duplicate, delete) | Page appears / goes; menu updates | N P | `page-management` | C |
| E11 | Duplicate an unpublished or hidden page (page menu and outline) | The copy is unpublished or hidden too (#3596 T2) | N P I | none | C |
| E12 | Rename a page whose address people use, then open the old address; repeat, move and delete it | The old address answers 301 to the newest one; the save question says old addresses keep working; an address set by hand refuses `javascript:` and the address of a live page | N P S | none | H |
| E10 | Turn on the Log plugin, set "Lowest level kept" to Info, save the outline | Counts only pages that changed, e.g. "Outline saved on site demo: 1 page created"; "no pages changed" when nothing did (#3508) | N P | none | H |

### F. Page history (revisions)

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| F1 | Open `?admin=revisions` (bare route) | Page history opens (#3508) | N P I | none | M |
| F2 | After a content edit | "Content edit" row by the right person: the HAX user on I, the git identity on N and P (#3508) | N P I | `revisions` (rows render; author not checked) | H |
| F3 | After structure-only saves | Newer structure rows on top; the newest content row reads "Current content" with its tooltip (#3508) | N P I | none | H |
| F4 | A new page's first outline save | Not reported as "Published" (#3508) | N P I | none | H |
| F5 | Restore a revision | Adds a new version; nothing lost | N P I | `page-recovery` | C |

### G. Files and media

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| G1 | Open Files | The list loads once (#3508) | N P I | none | M |
| G2 | Upload one file | One "upload complete", one list refresh (#3508), one "file created" log line | N P I | `files-phase2` (API only) | H |
| G3 | Crop, scale, rotate, rename, duplicate, delete | Each works on the file and updates references | N P | `files-ops` (API: list, filter, rename, delete) | C |
| G3b | Compress an image that is already small | It says so, and the file is not changed (#3596) | N P | none | M |
| G3c | Upload a portrait phone photo (EXIF orientation 6), then compress, scale, rotate and convert it | It is upright after the upload and after each step; Rotate turns it a quarter from there; an already small photo is not made larger (#3596) | N P | none | H |
| G4 | Upload larger than the server allows | A clear error; Media settings and Status warn when the Media limit exceeds the server's (#3508) | N P I | none | H |
| G5 | Accepted formats | Files outside the list are refused with a message that says which setting turned it off | N P | none | M |
| G6 | Folders in Files: make, rename, move files in, delete | Pages that use a file keep working after it moves; spaces in a folder name turn into dashes, as they do for files | N P | none | H |

### H. Site settings (site admin dialog)

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| H1 | Appearance: pick a theme in the theme browser, save | Site redraws in the theme; settings saved as site config | N P I | `site-theme` | H |
| H2 | Manifest / details: title, description, icon, author, social links | Each saves; theme shows them | N P I | `site-manifest-settings` | H |
| H3 | SEO settings | Saved and output in the page head | N P | `site-seo` | M |
| H4 | Blocks settings for the site | Turning a block off removes it from the tray | N P | `site-blocks-editor-settings` | M |
| H5 | Regions: edit where they show | Region records save; visitors see them | N P I | none | H |
| H6 | Site dashboard reports (accessibility, links, media, instructional, learning, cadence, freshness, metadata, components) | Each loads; long reports scroll inside their panel; alt text saved from a report is restorable and skips locked pages (spec); the editor page check opens a finding on first click (spec) | N P I | `alt-save-reports`, `page-check-open-finding` | M |
| H7 | Export (HTML, zip, pdf, docx, epub) | Exports download; whole-site pdf, docx and epub run as jobs | N P | `export-site`, `export-formats-auth` | H |
| H8 | Navigation in the site, prev/next, preload on intent | Pages load without a full reload | N P | `site-navigation`, `site-reads` | M |
| H9 | Plugins (Advanced): turn on remix-button and pick where it goes, use it, turn it off; open one plugin's Configure and save a setting | The list has only plugins this site can turn on (no importers, nothing blocked or not offered); one the system runs shows "On for every site" and can't be changed; the button appears in the footer spot picked and goes on turning it off; page content and other plugins' states are unchanged; secrets are never shown back | N P I | none (`plugins-extend` covers the system screen) | H |
| H10 | Every site plugin: turn it on, open its screen, look at a page signed out | No console errors, the screen passes axe, icons draw, nothing is on the page twice; on a site with no Domain nothing it writes has a made-up address (#3596 F1) | N P | none | H |
| H11 | Forms and Quiz: make one, place it, answer it signed out, read the answers | The answer is saved and private; a quiz is graded on the server and its answers are nowhere in the page; the CSV opens safely | N P | none | C |
| H12 | Views and Events: list pages, an event with a repeat, subscribe to the calendar | The lists follow the content; calendar links go to the site's own address | N P S | none | H |
| H16 | Set a Domain that has a folder (`https://example.org/blog`), then open and edit the site at its address on this install, signed in and out | Everything loads and saves; the canonical link is `<Domain>/<page>`; the feeds and the sitemap use the Domain at once (#3596) | N P | none | H |
| H17 | Maintenance mode: turn it on, look signed out | A short page with the message, status 503 with `Retry-After`; an admin still sees the site (#3596) | N P | none | H |
| H13 | Custom CSS and JS: break the page with it, then open the site with `?custom-code=off` | The recovery link in the warning opens this site without the code | N P | none | C |
| H14 | Glossary: add a term on its screen, look at a page that uses it, change it, delete it | Signed out, the first use on the page is explained (someone signed in sees the stored page); a name in use is refused and what was typed stays | N P | none | M |
| H15 | Edit the footer region in place | The hint sits under it, typing goes into the block just added, visitors see it | N P I | none | H |

### I. System settings (not on I)

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| I1 | Status | Runtime, server, version; the upload limit row shows the real limit and warns when Media exceeds it; separators between status links (#3508) | N P | none | H |
| I2 | Plugins: turn one on that requires others | Review lists "Also turns on (required)"; "Saved: N turned on, 0 turned off." | N P | `plugins-extend` | C |
| I3 | Plugins: turn it off | Review offers the now-unused ones under "No longer needed (optional)", unchecked (#3508) | N P | `plugins-extend` | C |
| I4 | After a plugin change | The dashboard shows what the plugin adds (e.g. "Import from Astro") without a reload (#3508) | N P | `plugins-extend` (contributions API) | H |
| I5 | Plugin Configure, then click the active panel | Configure opens the plugin's settings form; clicking Plugins again leaves it (#3508) | N P | none | M |
| I6 | Log plugin | Entries, filters, export, delete; trace mode records traces | N P | none | M |
| I7 | Kits list, Blocks on/off for the install, Themes list; turn one block off, save, close and open the screen again, turn off a second | Changes apply on the dashboard and in the editor; the first block is still off (#3596) | N P | `admin-system` (themes and skeletons API only) | H |
| I8 | Media settings | Values save; the upload size can't go past the server limit and says so | N P | `admin-system` (media API only) | H |
| I9 | Importer plugins (Astro, Jekyll, Hugo, Grav, Common Cartridge, ELMS:LN) | Each one, when on, imports a sample into a new site; off, it's not offered | N P | `plugins-extend` (Astro), `importers` (Jekyll, Hugo, Grav, Cartridge; ELMS:LN imports from an address only, so its plugin spec cases cover it) | C |

### J. Reading a site (visitor)

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| J1 | Aa menu: text settings, bold word starts, read aloud (voice, read from here) | Settings stick per browser; read aloud reads text, video and audio | N P S | none | M |
| J2 | My learning / learner progress | Only in themes that opt in; menus draw no progress | N P S | none | M |
| J3 | Consent-gated embeds (YouTube, Google) | The frame waits for consent; the choice is remembered in My Privacy | N P S | none | H |
| J4 | Custom 404 (Future Traveler lost page) | A missing page shows it, with the goggles report | N P S | none | M |
| J5 | A mistyped site URL under a folder | Shows the 404, never an endless "Loading…" | N | none | M |
| J6 | Skip link, one tab title, site title in the theme | Present | N P S | none | H |
| J7 | Theme sweep: every theme, **signed out**, wide and as a dark phone | Styled (DDD tokens are there: an editor's own page loads them, so signing out matters), one h1, axe clean, links are 24px targets (#3596 M5) | N P | none | H |
| J8 | Open `x/displays/search` and `x/displays/tags` by address | They answer 200; `x/nope` answers 404 (#3596 M2) | N P | none | M |

### K. Static and published sites

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| K1 | `site:build-static`, serve from a sub-folder | Pages, assets and the 404 work from any folder | S | none | H |
| K2 | Server-drawn themes | First paint is the theme, no layout shift, readable without JS | S | none | H |
| K3 | WebMCP tools on a static site; take over in the editor | Tools listed; the editor takes over cleanly | S N | none | M |
| K4 | Build a site with a Quiz or a Form, then with `--local-assets`, on a computer whose HAX serves several sites; open it with JavaScript on | The build names the pages; polls and events work; no "Search this site" box shows at the end of a page; visitors read a notice where the block was; no icon is missing with local assets (#3596 T7, M8) | S | none | H |

### L. The fun layer

| ID | What to do | Expected | Surfaces | Spec | Pri |
|---|---|---|---|---|---|
| L1 | Future Traveler eras, soundboard | Era changes look and sound | N P I S | none | M |
| L2 | Goggles AR (camera, opt-in) | Asks before the camera; no telemetry requests | N P | none | M |

## System message audit

Clicking through rows only reaches the messages those paths trigger. Once per release, also list
every message by script and read them together:

1. API message codes (`HAXCMSApiMessages` and the backends' message codes) and every English locale
   file (`elements/*/locales/*.en.json`).
2. For each: plain words, says what happened and what to do next, no internal names, the same
   wording for the same event in N and P, and a translation key (no hard-coded English).
3. File the misses as one checklist issue.

## Known differences between surfaces

Expected, not bugs. Move an entry out when it changes.

- I: System Settings (Extend, Media, Status) is blocked; template "user" scope is hidden.
- I: revisions are authored by the HAX user; N and P use the git identity.
- N: sites under `/_sites/`; P and I under `/sites/`.
- A deploy's own PHP limits (`upload_max_filesize`, `post_max_size`) cap uploads; HAX warns but can't
  raise them.

## Moving rows into automation

The haxcms-nodejs e2e suite is where a row becomes a spec; haxcms-php shares its helpers and should
run the same specs (it runs 8 of them today). For each Critical row with "none" in **Spec**:

1. Write the spec in haxcms-nodejs `test/e2e/`, finding controls by role and test ID
   (`<element>-<control>` data-testid, per the webcomponents AGENTS.md).
2. Assert the data on disk or through the API, not only the screen.
3. Port it to haxcms-php `test/e2e/`.
4. Put the spec name in this table.

Every Critical row has a spec, and haxcms-php runs the haxcms-nodejs specs (#3520): the spec files
are copies kept in step, and `helpers/flows.cjs` holds what differs (the editor at `/sites/<name>/`,
no in-process server). Specs get the site token from the session API (`fetchSiteToken`), never from
the server's own objects, so a new spec runs on both backends unchanged. What stays Node only:

- `alt-save-reports` step 4 sets the block change rate limit on the running server's config, which
  only an in-process server allows; it skips on PHP.
- PHP keeps its own versions of the 8 specs it had before (login, invalid-login, create-site,
  archive-site, edit-content, export-site, export-formats-auth, page-management).

Run the PHP suite against any server with `HAXCMS_E2E_NO_DDEV=1 HAXCMS_E2E_BASE_URL=<url>` (the
docroot must be the checkout). Each spec starts by clearing the sites the suite makes, since that
install is shared by the run.

## Changes

- 2026-12-10: First version, from the two #3508 passes on N, P and I.
- 2026-12-10: Specs for the Critical rows C2, D4, D5, E1, E5, E6, E7, F5, I2, I3, I4, I9.
- 2026-12-16: haxcms-php runs the Node specs; new specs `outline-depth` (E3), `page-lock` (E6 in the
  editor) and `importers` (I9 beyond Astro) (#3520).
- 2026-12-22: Row H9, plugins for one site (haxtheweb/issues#3506; called D27 there).
- 2026-12-30: Rows from the pass in haxtheweb/issues#3596: A8, A9, C11, D7b, E11, E12, G6, H10 to
  H15, J7, J8, K4. B6 and B8 say what is on the screen now.
- 2026-12-31: Rows G3b, H16 and H17, and what C10 expects, from the haxcms-nodejs pass (#3596).
