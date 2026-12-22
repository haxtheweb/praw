# Procurement

Answers an institution's review needs before it adopts HAX: accessibility and security, for the current release.

| Document | What it answers | Edition |
| --- | --- | --- |
| [Accessibility conformance reports](VPAT.md) | ITI VPAT 2.5Rev (WCAG edition), WCAG 2.2 A and AA: one report for the HAXcms editor, one for published site output | HAX 26.12.0 |
| [Open source HECVAT](HECVAT.md) | The product and application-security side of EDUCAUSE's HECVAT 4. The hosting side is left for whoever runs HAX | HAX 26.12.0 |
| [HECVAT 4.1.6 workbook](HAX-HECVAT-4.1.6-26.12.0.xlsx) | The same answers in EDUCAUSE's official HECVAT 4.1.6 spreadsheet, ready to hand to a campus security office. Hosting-only sections are marked as not applying to a self-hosted product | HAX 26.12.0 |

HAX is self-hosted, Apache-2.0 open source software. The project hosts no customer data, so hosting, network, backup, staffing and data-location answers come from the institution or provider that runs it. The HECVAT lists those sections.

Each release re-checks every answer against the main branch of each repository and stamps both documents with the release version. The accessibility reports are re-run from the gates named under their Evaluation methods; only rows whose evidence moved change. The HECVAT is reviewed at least yearly.

Questions: hax@psu.edu, or the unified issue queue, https://github.com/haxtheweb/issues. Security reports follow [SECURITY.md](../SECURITY.md).
