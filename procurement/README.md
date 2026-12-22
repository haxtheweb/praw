# Procurement

Answers an institution's review needs before it adopts HAX: accessibility, security, privacy, licensing and export control, for the current release.

| Document | What it answers | Edition |
| --- | --- | --- |
| [Accessibility conformance reports](VPAT.md) | ITI VPAT 2.5Rev (WCAG edition), WCAG 2.2 A and AA: one report for the HAXcms editor, one for published site output | HAX 26.12.0 |
| [Open source HECVAT](HECVAT.md) | The product and application-security side of EDUCAUSE's HECVAT 4. The hosting side is left for whoever runs HAX | HAX 26.12.0 |
| [HECVAT 4.1.6 workbook](HAX-HECVAT-4.1.6-26.12.0.xlsx) | The same answers in EDUCAUSE's official HECVAT 4.1.6 spreadsheet, ready to hand to a campus security office. Hosting-only sections are marked as not applying to a self-hosted product | HAX 26.12.0 |
| [Accessibility conformance reports, International edition](VPAT-INT.md) | ITI VPAT 2.5Rev INT: WCAG 2.2 A and AA, Revised Section 508 and EN 301 549, for the editor and for published sites | HAX 26.12.0 |
| [Accessibility roadmap](ACCESSIBILITY-ROADMAP.md) | What is planned to close the gaps the conformance reports name | HAX 26.12.0 |
| [Privacy and data-processing statement](PRIVACY.md) | FERPA, GDPR and COPPA posture: who controls the data, what is stored where, cookies, consent, third parties | HAX 26.12.0 |
| [License and third-party notices](NOTICES.md) | Apache-2.0, how dependency licenses are checked, dual-license elections, and the [release-wide component list](notices/HAX-26.12.0-third-party.md) | HAX 26.12.0 |
| [Export control statement](EXPORT.md) | Why published open source HAX is not subject to the EAR, and the encryption note | HAX 26.12.0 |

HAX is self-hosted, Apache-2.0 open source software. The project hosts no customer data, so hosting, network, backup, staffing and data-location answers come from the institution or provider that runs it. The HECVAT lists those sections.

Each release re-checks every answer against the main branch of each repository and stamps every document with the release version. The accessibility reports are re-run from the gates named under their Evaluation methods; only rows whose evidence moved change. The HECVAT is reviewed at least yearly.

Questions: hax@psu.edu, or the unified issue queue, https://github.com/haxtheweb/issues. Security reports follow [SECURITY.md](../SECURITY.md).
