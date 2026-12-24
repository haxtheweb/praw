# HAX accessibility conformance reports (VPAT 2.5Rev WCAG)

HAX 26.12.0 · report date 15 December 2026 · maintained by the HAXTheWeb project

## Status and scope

These are the accessibility conformance reports (ACRs) for HAX, following the ITI VPAT 2.5Rev WCAG edition, against WCAG 2.2 Level A and AA. They follow the move to WCAG 2.2 AA in [haxtheweb/issues#3522](https://github.com/haxtheweb/issues/issues/3522).

There are two reports:

| Report | Covers | Repos |
| --- | --- | --- |
| 1. HAXcms editor | Sites dashboard (workbench), site editor, Site Settings panels, outline designer, sign in, PHP installer, the browser.hax.cloud host page | [webcomponents](https://github.com/haxtheweb/webcomponents), [haxcms-nodejs](https://github.com/haxtheweb/haxcms-nodejs), [haxcms-php](https://github.com/haxtheweb/haxcms-php), [haxcms-browser](https://github.com/haxtheweb/haxcms-browser) |
| 2. Published site output | What a site visitor gets: the server's HTML page shell, the bundled themes, and every HAX block as rendered | [webcomponents](https://github.com/haxtheweb/webcomponents), [haxcms-nodejs](https://github.com/haxtheweb/haxcms-nodejs), [haxcms-php](https://github.com/haxtheweb/haxcms-php) |

The HAX CLI ([create](https://github.com/haxtheweb/create)) is not a web interface and has its own statement; it is out of scope here. Site exports other than HTML (PDF, DOCX, EPUB) are not web content and are also out of scope.

Every remark below comes from the repos' accessibility statements and the audits behind them: [#3376](https://github.com/haxtheweb/issues/issues/3376), [#3432](https://github.com/haxtheweb/issues/issues/3432), [#3522](https://github.com/haxtheweb/issues/issues/3522) and [webcomponents#1844](https://github.com/haxtheweb/webcomponents/pull/1844). Of the 112 rows, six in Report 2 are Partially Supports, each with the pull request that fixes it: 2.1.1, 2.4.3, 4.1.2, 1.4.10, 2.4.6 and 4.1.3. They were found on 23 and 24 December 2026, testing the released version by screen reader ([#3562](https://github.com/haxtheweb/issues/issues/3562)), by keyboard and at phone width. The rest are Supports or Not Applicable.

**Regenerating each release.** Re-run the gates named under Evaluation methods, update the version and date, and change only the rows whose evidence moved. Known exceptions come from the shrink-only baselines and each statement's Known Limitations.

## Report 1: HAXcms editor

| Field | Value |
| --- | --- |
| Name of product | HAXcms editor (HAX sites dashboard, site editor and administration) |
| Version | 26.12.0 (evaluated on `main` / `master`, 15 December 2026) |
| Report date | 15 December 2026 |
| Product description | Open source (Apache-2.0) authoring system for websites, courses and portfolios built from web components. Runs on a Node.js or PHP server, or entirely in a browser tab at browser.hax.cloud. |
| Contact | hax@psu.edu · [haxtheweb/issues](https://github.com/haxtheweb/issues) |
| Applicable standard | WCAG 2.0, 2.1 and 2.2, Level A and AA. Level AAA was not evaluated. |

**Notes.** The editor's interface comes from haxtheweb/webcomponents and is served unchanged by both backends, which are kept to identical behavior. The browser.hax.cloud host page (status bar, folder buttons, Details panel) comes from haxcms-browser. Sign in through an outside single sign-on provider follows that provider and is not covered.

**Evaluation methods**

- axe-core, WCAG 2.0, 2.1 and 2.2 A and AA, with target size (2.5.8) turned on, in 444 element test files; a violation fails the pull request.
- Every HAX block as HAX inserts it, on one page, light and dark, WCAG 2.2 A and AA (`test:all-blocks-a11y`, blocking).
- Per-PR gates on element demos: contrast light and dark, forced colors, focus visibility, 320px reflow, target size, dark mode, reduced motion. Known failures sit in shrink-only baselines.
- `test:focus-obscured`: tabs through all 66 themes with the editor bar at desktop and phone width (132 runs) and fails when a focused control is hidden (2.4.11).
- haxcms-browser host page: axe 2.2 A and AA, light and dark, Details open and closed; blocking.
- haxcms-nodejs end-to-end suite: axe 2.2 A and AA on 27 of 41 files driving the real dashboard and editor. Reports but does not block, except the alt-text reports screen. haxcms-php mirrors it nightly.
- Manual review: keyboard Tab walks of the editor (#3376); a review of every draggable control (2.5.7) and of consistent help, redundant entry and sign in (3.2.6, 3.3.7, 3.3.8) by reading and running the code (#3522).
- Recurring audits: a full accessibility pass over components, themes and the editor at least monthly, usually more often, alongside monthly security and translation passes. Each finding is fixed and gated. Recent rounds: a component deep dive ([#1538](https://github.com/haxtheweb/webcomponents/pull/1538), [#1545](https://github.com/haxtheweb/webcomponents/pull/1545), [#1549](https://github.com/haxtheweb/webcomponents/pull/1549)), the whole HAX network ([#1621](https://github.com/haxtheweb/webcomponents/pull/1621)), every block and theme against WCAG 2.2 ([#1830](https://github.com/haxtheweb/webcomponents/pull/1830), [#1844](https://github.com/haxtheweb/webcomponents/pull/1844)), the VPAT criteria ([#1857](https://github.com/haxtheweb/webcomponents/pull/1857)) and every demo page ([#1884](https://github.com/haxtheweb/webcomponents/pull/1884)).
- Accessibility tree review: walking the tree the browser exposes to assistive technology to check roles, names, states and reading order, with tests that assert what it reports for the focused control ([ax-tree-plugin.mjs](https://github.com/haxtheweb/webcomponents/blob/master/scripts/lib/ax-tree-plugin.mjs)).
- A first screen reader pass with Orca and Chrome on Linux (24 December 2026) covered five editor and visitor tasks ([how it runs](https://github.com/haxtheweb/haxcms-nodejs/tree/main/test/screen-reader)).
- Not done: formal testing with NVDA, JAWS, VoiceOver or TalkBack, or by assistive technology users.

**Terms.** Supports: the functionality meets the criterion without known defects, or meets it with an equivalent facilitation. Partially Supports: some functionality does not meet the criterion. Does Not Support: the majority of functionality does not meet it. Not Applicable: the criterion is not relevant to the product.

**Legal disclaimer.** HAX is free, open source software provided as is under the Apache-2.0 license. This report describes the state of the software on the date above, as tested by its maintainers. It is not a warranty, and conformance of a site also depends on the content its authors add.

### Editor: WCAG 2.x Level A

"Scripted" in a remark means `yarn test:vpat-criteria` (webcomponents) checks it, weekly and on every release tag.

| Criteria | Conformance Level | Remarks and explanations |
| --- | --- | --- |
| 1.1.1 Non-text Content | Supports | Icon buttons fall back to visible text, the host title or a readable icon name; upload fields and the Configure tray are labelled (#3376). |
| 1.2.1 Audio-only and Video-only (Prerecorded) | Not Applicable | The editor has no prerecorded media of its own. Media authors add is covered in Report 2. |
| 1.2.2 Captions (Prerecorded) | Not Applicable | As 1.2.1. |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) | Not Applicable | As 1.2.1. |
| 1.3.1 Info and Relationships | Supports | axe blocks on every PR. #3376 fixed the top bar `menubar` roles, nested controls in Merlin results, cross-root `aria-controls` and list markup. |
| 1.3.2 Meaningful Sequence | Supports | Reading and focus order follow the visual order; browser.hax.cloud's order was fixed in #3432. |
| 1.3.3 Sensory Characteristics | Supports | Scripted phrase scan of every English interface string and HAX setting: no instruction relies on shape, position or color alone. |
| 1.4.1 Use of Color | Supports | Status changes are stated in words, not by color alone; the host page's status dot is decorative and hidden. |
| 1.4.2 Audio Control | Supports | No audio plays automatically. Merlin's voice is off until the user turns it on. |
| 2.1.1 Keyboard | Supports | Keyboard Tab walks of the editor (#3376). Every drag has a keyboard and single-pointer route: Move up / Move down, indent and outdent (#3522). |
| 2.1.2 No Keyboard Trap | Supports | Escape, then Tab, leaves the editing area; this is announced when editing starts. |
| 2.1.4 Character Key Shortcuts | Supports | Scripted: 46 printable keys pressed outside a field, in the editor and over all 66 themes, did nothing. Editor shortcuts all use Ctrl+Shift. |
| 2.2.1 Timing Adjustable | Supports | The sign-in token renews itself while in use; a session ends only after 24 hours without use, past the 20-hour exception. |
| 2.2.2 Pause, Stop, Hide | Supports | Scripted with motion allowed: nothing in the editor moves, blinks or plays for over 5 seconds. |
| 2.3.1 Three Flashes or Below Threshold | Supports | Scripted screenshot sampling found no flashing area (worst 0.6 changes a second). |
| 2.4.1 Bypass Blocks | Supports | Skip link to the content area, kept visible above the editor bar (#1844); browser.hax.cloud skip link added (#3432). |
| 2.4.2 Page Titled | Supports | Dashboard and editor pages carry titles. |
| 2.4.3 Focus Order | Supports | Merlin's search no longer takes focus on load, so focus starts at the top bar (#3432). |
| 2.4.4 Link Purpose (In Context) | Supports | Calls to action keep their visible text as the name; "Not you?" on sign in is a button (#3376). |
| 2.5.1 Pointer Gestures | Supports | No path or multipoint gesture is required; pan and zoom maps have zoom buttons and centre on a click. |
| 2.5.2 Pointer Cancellation | Supports | Scripted: 60 editor controls pressed and released away from the control; none acted. The top bar's house and user menus open on hover, not on press. |
| 2.5.3 Label in Name | Supports | Accessible names contain the visible label (#3376). |
| 2.5.4 Motion Actuation | Not Applicable | Nothing is triggered by moving the device. |
| 3.1.1 Language of Page | Supports | `lang` is set; the editor interface is translated into 100+ locales. |
| 3.2.1 On Focus | Supports | Scripted: Tab through 60 editor stops opened no page, dialog or mode change, and focus never moved on its own. |
| 3.2.2 On Input | Supports | Scripted: changing each of the 53 fields in the Site Settings forms (Site, SEO, Author, Appearance, Features, Blocks, Editor) opened no page or dialog and never left the screen. |
| 3.2.6 Consistent Help | Supports | Help (Merlin search, which also opens the goggles) sits in the same place in the top bar of the editor and the dashboard (#3522). |
| 3.3.1 Error Identification | Supports | Scripted on Site Settings, site creation and sign in: every error is shown in text, and the field in error (only that one) is marked invalid and stays marked when focus reaches it ([webcomponents#1858](https://github.com/haxtheweb/webcomponents/pull/1858)). |
| 3.3.2 Labels or Instructions | Supports | Fields use simple-fields with visible labels; 54 blank upload labels were fixed (#3376). |
| 3.3.7 Redundant Entry | Supports | Site creation asks for each value once and keeps it when creation fails (#3522). |
| 4.1.1 Parsing | Supports | Obsolete in WCAG 2.2 and treated as supported, per the VPAT 2.5 guidance. |
| 4.1.2 Name, Role, Value | Supports | axe blocks on every PR. The active editing block is named ("Paragraph, editing"); simple-picker, simple-fields and outline-player ARIA fixed (#3376). Roles, names and states reviewed in the browser's accessibility tree. Not yet tested with NVDA, JAWS, VoiceOver or TalkBack. |

### Editor: WCAG 2.x Level AA

| Criteria | Conformance Level | Remarks and explanations |
| --- | --- | --- |
| 1.2.4 Captions (Live) | Not Applicable | The editor has no live media. |
| 1.2.5 Audio Description (Prerecorded) | Not Applicable | The editor has no prerecorded media of its own. |
| 1.3.4 Orientation | Supports | Scripted: no style sheet in the editor shows, hides or rotates content by orientation. |
| 1.3.5 Identify Input Purpose | Supports | Sign in fields carry `autocomplete` username and current-password (#1844). |
| 1.4.3 Contrast (Minimum) | Supports | Contrast in light and dark blocks on every PR. #3376 fixed the app-hax active menu item (2:1) and dimmed navigation in edit mode. |
| 1.4.4 Resize Text | Supports | Scripted at 200%: no text is cut off. Merlin's results keep a readable width on narrow windows, so its goggles hint wraps ([webcomponents#1857](https://github.com/haxtheweb/webcomponents/pull/1857)). |
| 1.4.5 Images of Text | Supports | Interface text is real text. |
| 1.4.10 Reflow | Supports | Checked at 320px on every PR, with no known exceptions. The outline designer's status bar now pins only on screens 600px and wider, so it no longer covers rows on a phone. |
| 1.4.11 Non-text Contrast | Supports | Scripted, light and dark: every field boundary reaches 3:1. Merlin's and the block browser's filter fields draw theirs on a wrapper, which the check now follows. Icon buttons pass; controls dimmed while editing are inactive and exempt. |
| 1.4.12 Text Spacing | Supports | Scripted: with WCAG text spacing applied in every shadow root, no editor text is cut off. |
| 1.4.13 Content on Hover or Focus | Supports | Scripted: all 9 editor tooltips stay up while the pointer moves onto them and close on Escape. |
| 2.4.5 Multiple Ways | Supports | Pages of a site are reached from the site menu, the outline designer and Merlin search. |
| 2.4.6 Headings and Labels | Supports | Panels and fields have descriptive headings and labels (#3376). |
| 2.4.7 Focus Visible | Supports | Focus visibility blocks on every PR, including forced colors. |
| 2.4.11 Focus Not Obscured (Minimum) | Supports | Scripted check: 66 themes under the editor bar at desktop and phone width, 132 of 132 runs pass (#1844). |
| 2.5.7 Dragging Movements | Supports | Every drag has a single-pointer alternative: Move up / Move down, indent and outdent; grade-book rubric tags pick and place by click (#3522, #1844). |
| 2.5.8 Target Size (Minimum) | Supports | axe target-size blocks on every PR. Two failures found in the baseline (a11y-menu-button and the learning activity report's show all pages button) are fixed. |
| 3.1.2 Language of Parts | Supports | The interface shows one language at a time, set by the user's locale. |
| 3.2.3 Consistent Navigation | Supports | The top bar and its controls keep the same order on every screen. |
| 3.2.4 Consistent Identification | Supports | The same function uses the same icon and label throughout. |
| 3.3.3 Error Suggestion | Supports | Scripted with 3.3.1: each message says how to fix the input ("Enter a name for the site.", "Try again in 2 minute(s)."). A wrong username or password doesn't say which, under the criterion's security exception. |
| 3.3.4 Error Prevention (Legal, Financial, Data) | Supports | Deleted pages go to a recoverable trash, and page revisions can be restored. |
| 3.3.8 Accessible Authentication (Minimum) | Supports | No puzzle or memory test; paste is allowed; password managers can fill; show-password is keyboard reachable (#1844). Single sign-on follows the provider. |
| 4.1.3 Status Messages | Supports | Scripted: toasts are live regions (role status, or alert for errors) before their text arrives, and a test toast was announced. |

## Report 2: Published site output

| Field | Value |
| --- | --- |
| Name of product | HAXcms published site output (themes and HAX blocks as site visitors see them) |
| Version | 26.12.0 (evaluated on `main` / `master`, 15 December 2026; the Partially Supports rows on the released 26.12.2, 24 December 2026) |
| Report date | 15 December 2026 |
| Product description | The HTML pages a HAX site serves or publishes statically: the server's page shell, the 66 bundled themes and every HAX block. |
| Contact | hax@psu.edu · [haxtheweb/issues](https://github.com/haxtheweb/issues) |
| Applicable standard | WCAG 2.0, 2.1 and 2.2, Level A and AA. Level AAA was not evaluated. |

**Notes.** This report covers what HAX controls: themes, blocks and the page shell. Text alternatives, captions, transcripts, heading order and link wording in a site depend on its authors. HAX gives authors the means (alt fields, caption and transcript fields, the built-in Accessibility report), and those means are what the remarks describe. Custom themes and code a site adds are not covered.

**Evaluation methods.** Every HAX block on one page, light and dark, WCAG 2.2 A and AA, blocking (`test:all-blocks-a11y`). Element demo gates as in Report 1. `test:focus-obscured` on all 66 themes. 47 themes in light and dark with a 320px reflow check of every theme (#3376). Every site in the HAX network: 54 page scans in desktop light, desktop dark and 390px mobile, with a keyboard walk and pixel-sampled contrast (#3432). The recurring audits and accessibility tree reviews in Report 1 cover published output too. Screen reader testing so far is the Orca pass in Report 1.

### Published output: WCAG 2.x Level A

| Criteria | Conformance Level | Remarks and explanations |
| --- | --- | --- |
| 1.1.1 Non-text Content | Supports | Image blocks take alt text, and the Accessibility report flags missing alt, alt under 3 words and alt such as image or icon. Theme and block images have alt or are marked decorative (#3376, #3432). |
| 1.2.1 Audio-only and Video-only (Prerecorded) | Supports | Media blocks accept a transcript; the author supplies it. |
| 1.2.2 Captions (Prerecorded) | Supports | video-player accepts caption tracks (WebVTT); the author supplies them. |
| 1.2.3 Audio Description or Media Alternative (Prerecorded) | Supports | A transcript or an audio description track can serve; the author supplies it. |
| 1.3.1 Info and Relationships | Supports | All blocks pass axe in light and dark. #3432 fixed landmarks and heading levels. site-top-menu now wraps content slotted beside its links in a list item, so its list holds only list items. |
| 1.3.2 Meaningful Sequence | Supports | Themes keep reading order equal to source order. |
| 1.3.3 Sensory Characteristics | Supports | Scripted phrase scan of every English block and theme string: no instruction relies on shape, position or color alone. |
| 1.4.1 Use of Color | Supports | Scripted: axe's link-in-text-block rule over all 66 themes and the blocks page found no links told apart by color alone, and none left to review. |
| 1.4.2 Audio Control | Supports | Players start paused with controls. Background videos (ddd-hero, the media banner) are muted, start paused for reduced motion, and have a pause button. |
| 2.1.1 Keyboard | Partially Supports | Known defect in 26.12.0 to 26.12.2: copying a link to a heading takes a mouse click on it. The next release adds a button for it ([webcomponents#1931](https://github.com/haxtheweb/webcomponents/pull/1931)). Otherwise quiz blocks (matching, tagging, sorting, drop zones) work by click and keyboard; media-image zoom is a named button; ddd-card scrolling descriptions take focus (#3432, #3522). |
| 2.1.2 No Keyboard Trap | Supports | No trap found in keyboard walks of the network sites or the scripted Tab runs through all 66 themes. |
| 2.1.4 Character Key Shortcuts | Supports | Scripted: 46 printable keys pressed outside a field, in all 66 themes and on the blocks page, did nothing. No theme or block binds a single-key shortcut. |
| 2.2.1 Timing Adjustable | Supports | No theme or block sets a time limit; question blocks count attempts, not time. |
| 2.2.2 Pause, Stop, Hide | Supports | Scripted with motion allowed: nothing in the 66 themes or on the blocks page moves, blinks or plays for over 5 seconds without a pause control. |
| 2.3.1 Three Flashes or Below Threshold | Supports | Scripted screenshot sampling of all 66 themes (terrible-\* included) and the blocks page: no flashing area; the worst was 0.6 changes a second. |
| 2.4.1 Bypass Blocks | Supports | The skip link is the first focus stop in HAXsite themes and stays visible on phones (#3432, #1844). |
| 2.4.2 Page Titled | Supports | The server writes the page title and description into every page shell. |
| 2.4.3 Focus Order | Partially Supports | Known defect in 26.12.0 to 26.12.2: after following a link to another page of the site, focus stays on that link instead of moving to the new page. The fix is for the next release ([webcomponents#1924](https://github.com/haxtheweb/webcomponents/pull/1924)). Otherwise focus order follows the page in the network sites' keyboard walk (#3432). |
| 2.4.4 Link Purpose (In Context) | Supports | Theme links are named; the empty Polaris logo link was removed (#3376). Link wording in content is the author's. |
| 2.5.1 Pointer Gestures | Supports | Pan and zoom maps have buttons and centre on a click. |
| 2.5.2 Pointer Cancellation | Supports | Scripted: 318 controls on the blocks page and 40 per theme, pressed and released away from the control; none acted. |
| 2.5.3 Label in Name | Supports | Accessible names contain the visible label. |
| 2.5.4 Motion Actuation | Not Applicable | Nothing is triggered by moving the device. |
| 3.1.1 Language of Page | Supports | `lang` and `dir` come from the site language, right-to-left languages included (#3376). |
| 3.2.1 On Focus | Supports | Scripted: Tab through all 66 themes and the blocks page opened no page or dialog, and focus never moved on its own. |
| 3.2.2 On Input | Supports | Scripted: changing every select, checkbox and radio on the blocks page opened no page or dialog. |
| 3.2.6 Consistent Help | Not Applicable | Themes add no help mechanism; help an author adds is theirs to place. |
| 3.3.1 Error Identification | Supports | Scripted: question blocks say what is wrong in text and announce it ("Incorrect", "Enter a number, like 18.5", "Place a label on every region (0 of 5)"). |
| 3.3.2 Labels or Instructions | Supports | Quiz fields are labelled; the matching-question select was fixed (#3376). |
| 3.3.7 Redundant Entry | Not Applicable | Published sites have no multi-step process asking for the same information. |
| 4.1.1 Parsing | Supports | Obsolete in WCAG 2.2 and treated as supported, per the VPAT 2.5 guidance. |
| 4.1.2 Name, Role, Value | Partially Supports | Known defect in 26.12.0 to 26.12.2: the image zoom viewer takes focus but has no role or name, and menu, Previous and Next links are read out as both a button and a link. The fix is for the next release ([webcomponents#1934](https://github.com/haxtheweb/webcomponents/pull/1934)). Otherwise all blocks pass axe in light and dark, blocking. Roles, names and states reviewed in the browser's accessibility tree. Not yet tested with NVDA, JAWS, VoiceOver or TalkBack. |

### Published output: WCAG 2.x Level AA

| Criteria | Conformance Level | Remarks and explanations |
| --- | --- | --- |
| 1.2.4 Captions (Live) | Not Applicable | No HAX block streams live media. |
| 1.2.5 Audio Description (Prerecorded) | Supports | video-player takes an audio description track (`audio-description-source`), and a viewer's choice to hear it is remembered for every video. The author supplies the track. |
| 1.3.4 Orientation | Supports | Scripted: no style sheet in any theme or block shows, hides or rotates content by orientation. One block (page-section) only resizes for short landscape screens. |
| 1.3.5 Identify Input Purpose | Not Applicable | Published sites collect no personal information from visitors. |
| 1.4.3 Contrast (Minimum) | Supports | Themes pass in light and dark (#3376, #3432), terrible-\* included: terrible-resume's site name is now white on its blue bar (was 2.95:1). |
| 1.4.4 Resize Text | Supports | Scripted at 200% on all 66 themes: no text is cut off. Header and page titles that ended in an ellipsis in nine themes now wrap ([#1857](https://github.com/haxtheweb/webcomponents/pull/1857)). |
| 1.4.5 Images of Text | Supports | Themes use real text. Images an author uploads are the author's. |
| 1.4.10 Reflow | Partially Supports | Known defect in 26.12.0 to 26.12.2: a page with a very long word, a long title or some editable tables can scroll sideways at 320px. The fix is for the next release ([webcomponents#1931](https://github.com/haxtheweb/webcomponents/pull/1931)). Otherwise every theme reflows at 320px with no sideways scroll, terrible-\* included: their 1999-style layout tables now stack below 600px. Code samples scroll inside their own box, which the criterion allows. |
| 1.4.11 Non-text Contrast | Supports | Scripted on all 66 themes, light and dark: every field boundary and every icon reaches 3:1, after fixes to search fields, question fields, music-player's play icon ([#1857](https://github.com/haxtheweb/webcomponents/pull/1857)), the Outline Actions button, collections-theme’s Back to top and spacebook-theme’s search icon ([#1858](https://github.com/haxtheweb/webcomponents/pull/1858)). Icons are measured from their own color; the few over a background image were checked by eye. |
| 1.4.12 Text Spacing | Supports | Scripted with WCAG text spacing in every shadow root, on all 66 themes and every block: no text is cut off. Menu titles, captions, timeline headings and tape spines wrap or grow instead ([#1857](https://github.com/haxtheweb/webcomponents/pull/1857)). |
| 1.4.13 Content on Hover or Focus | Supports | Scripted. Tooltips and the footnote preview stay open while the pointer moves onto them, close with Escape wherever focus is, and open on the side that has room ([#1857](https://github.com/haxtheweb/webcomponents/pull/1857)). |
| 2.4.5 Multiple Ways | Supports | Every theme pairs its menu with search, breadcrumbs or previous and next, and Merlin's site search is on every HAX site. |
| 2.4.6 Headings and Labels | Partially Supports | Known defect in 26.12.0 to 26.12.2: the move buttons in a sorting question do not name the item they move. The fix is for the next release ([webcomponents#1924](https://github.com/haxtheweb/webcomponents/pull/1924)). Otherwise theme and block headings and labels are descriptive; heading wording in content is the author's. |
| 2.4.7 Focus Visible | Supports | Focus visibility, forced colors included, is gated on every PR. |
| 2.4.11 Focus Not Obscured (Minimum) | Supports | All 66 themes at desktop and phone width pass (132 runs). Phone footer trays no longer cover focus (#1844). |
| 2.5.7 Dragging Movements | Supports | Quiz blocks pick and place by click; pan and zoom maps centre on a click (#3522, #1844). |
| 2.5.8 Target Size (Minimum) | Supports | axe target-size blocks on every PR, with no known exceptions. vhs-blog-theme's controller, once picked up, now shows its smallest buttons at 25.9px. |
| 3.1.2 Language of Parts | Supports | The text toolbar's Language button marks a selected passage with its language, and only writes well-formed language codes ([#1857](https://github.com/haxtheweb/webcomponents/pull/1857)). |
| 3.2.3 Consistent Navigation | Supports | The theme renders the same menu in the same place on every page. |
| 3.2.4 Consistent Identification | Supports | Blocks and themes use the same labels for the same functions. |
| 3.3.3 Error Suggestion | Supports | Scripted: question feedback suggests a fix where that doesn't give the answer away ("Enter a number, like 18.5", sorting hints). Naming the right answer would defeat the quiz, which the criterion exempts. |
| 3.3.4 Error Prevention (Legal, Financial, Data) | Not Applicable | Published sites take no legal or financial submissions. |
| 3.3.8 Accessible Authentication (Minimum) | Not Applicable | Published sites have no sign in. |
| 4.1.3 Status Messages | Partially Supports | Known defect in 26.12.0 to 26.12.2: a11y-media-player reads out its running time every second, and moving an item in a sorting question is not announced. The fix is for the next release ([webcomponents#1924](https://github.com/haxtheweb/webcomponents/pull/1924)). Otherwise, scripted: question feedback (multiple choice, true or false, numeric, sorting, drop zones, reading analysis) lands in a live region without moving focus. |

## Known limitations

- A first screen reader pass with Orca and Chrome on Linux (24 December 2026) covered five editor and visitor tasks. NVDA, JAWS, VoiceOver and TalkBack have not been used yet. Beyond those tasks, 1.3.1, 4.1.2 and 4.1.3 rest on automated checks, recurring audits and accessibility tree reviews.
- The scripted criteria checks (`scripts/vpat-criteria-check.mjs` in [webcomponents](https://github.com/haxtheweb/webcomponents)) report on every release tag but do not yet block pull requests.
- The haxcms-nodejs end-to-end axe checks report but do not yet block.
