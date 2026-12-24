# HAX accessibility roadmap

HAX 26.12.0 · maintained by the HAXTheWeb project

HAX's [accessibility conformance reports](VPAT.md) rate every WCAG 2.2 A and AA criterion for the editor as Supports or Not Applicable. For published sites, six are Partially Supports in 26.12.0 to 26.12.2, with fixes going into the next release. The [International edition](VPAT-INT.md) adds Section 508 and EN 301 549 and rates use without vision, conversions to other formats, PDF export and caption display settings as Partially Supports or Does Not Support. This roadmap lists what is planned to close those gaps and to make the existing results hold over time.

| Item | Why | Status |
| --- | --- | --- |
| Release the fixes for published sites | WCAG 2.1.1, 2.4.3, 4.1.2, 1.4.10, 2.4.6 and 4.1.3 are Partially Supports until then | [webcomponents#1924](https://github.com/haxtheweb/webcomponents/pull/1924) and [webcomponents#1931](https://github.com/haxtheweb/webcomponents/pull/1931) are merged; [webcomponents#1934](https://github.com/haxtheweb/webcomponents/pull/1934) is in review |
| Screen reader pass: NVDA and VoiceOver at least, on the editor and two themes | Section 508 302.1 and EN 301 549 4.2.1 (use without vision) rest on automated checks, keyboard walks and accessibility tree reviews, as do WCAG 1.3.1, 4.1.2 and 4.1.3 | Started: Orca with Chrome runs five editor and visitor tasks. NVDA and VoiceOver planned |
| Make the scripted VPAT criteria checks blocking | They run on every release tag and weekly, but report only. Blocking them keeps the criteria they cover from regressing ([vpat-criteria.yml](https://github.com/haxtheweb/webcomponents/blob/master/.github/workflows/vpat-criteria.yml)) | Planned |
| Make the haxcms-nodejs end-to-end axe checks blocking | The real dashboard and editor are checked in 27 of 41 end-to-end files, report-only today | Planned, after the admin interface settles |
| Test conversions and PDF export | Section 508 504.2.1 and 504.2.2, EN 301 549 5.4 and 11.8.3: DOCX, PPTX, EPUB and PDF conversions are not evaluated, and PDF export is not PDF/UA | Planned |
| Evaluate caption display settings | EN 301 549 7.1.4: caption size, colour and font settings in the video player are not evaluated | Planned |
| Independent third-party accessibility audit | The recurring audits so far are the maintainers' own | Not scheduled |

Already in place, and kept: a full accessibility pass at least monthly, usually more often, that includes walking the browser's accessibility tree; and axe accessibility, colour contrast in light and dark, forced colours, focus visibility, 320px reflow, target size, dark mode and reduced motion checks that block every pull request in webcomponents. Every HAX block is checked together on one page; and all 66 themes are checked for focus hidden under the editor bar. See the Evaluation methods in the [WCAG edition](VPAT.md).

The status column changes as each item lands, and both conformance reports are regenerated each release. Report an accessibility problem in the unified issue queue, https://github.com/haxtheweb/issues, or to hax@psu.edu.
