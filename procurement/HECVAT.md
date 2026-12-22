# HAX open source HECVAT (product and application security)

HAX 26.12.0 · answers checked 22 December 2026 · maintained by the HAXTheWeb project

## Scope

This document pre-answers the product and application-security side of the EDUCAUSE Higher Education Community Vendor Assessment Toolkit (HECVAT 4) for HAX: HAXcms (haxcms-php and haxcms-nodejs), the HAX editor and web components, the HAX CLI, and HAXcms Make. Hosting and operations answers belong to whoever runs HAX, and are left for them.

- **Who answers what.** HAX is Apache-2.0 open source software maintained by the HAXTheWeb project at Penn State. The project does not host customer data. An institution that runs HAX itself, or a provider that runs it for them, completes the hosting, datacenter, staffing and business-continuity sections.
- **Version.** This edition is stamped HAX 26.12.0, alongside the accessibility conformance reports (VPAT 2.5Rev WCAG). Answers were checked against the main branch of each repository on December 22, 2026, which is what the HAX CDN and hax.psu.edu run. Each release re-checks and re-stamps it.
- **Workbook.** The same answers are in EDUCAUSE's official HECVAT 4.1.6 spreadsheet: [HAX-HECVAT-4.1.6-26.12.0.xlsx](HAX-HECVAT-4.1.6-26.12.0.xlsx). It answers as a self-hosted, non-cloud product, so the Product and Infrastructure tabs are marked as not applying, and the On-Premises section is filled in.
- **Evidence.** Every answer points to a public repository, workflow or issue so a reviewer can check it. Where something is not in place, the answer says so.

## Product and project

HAX is a self-hosted, file-based authoring platform with no database and no telemetry. It is maintained in the open, and every policy below is public.

| Topic | Answer | Evidence |
| --- | --- | --- |
| Product | HAXcms: a site builder and editor made of accessible web components. It runs on PHP (haxcms-php) or Node.js (haxcms-nodejs), from the HAX CLI, in the browser (Make), or as a desktop app. | [haxtheweb.org](https://haxtheweb.org) |
| Maintainer | The HAXTheWeb project, founded at and backed by Penn State. | [GOVERNANCE.md](https://github.com/haxtheweb/issues/blob/master/GOVERNANCE.md) |
| License | Apache-2.0 on every repository. No paid tier or license key. | [LICENSE](https://github.com/haxtheweb/issues/blob/master/LICENSE) |
| Hosting model | Self-hosted, or run by a provider. The project hosts no customer data. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Data store | Plain files: HTML pages, `site.json` and uploads per site; account settings in the instance’s config folder. No database. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Telemetry | None. HAXcms ships no analytics and does not track site visitors. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Supported versions | Evergreen: only the latest release is supported. Fixes ship as point releases (for example 26.12.1). Longer support for an older release comes from service providers. | [Security policy](https://github.com/haxtheweb/issues/blob/master/SECURITY.md) |
| Content longevity | Content made with HAX since 2020 keeps working. Fixture sites from each year, 2021 to 2026, are upgraded and tested weekly and on every release tag. | [old-sites-weekly.yml](https://github.com/haxtheweb/create/blob/main/.github/workflows/old-sites-weekly.yml) |
| Contact | hax@psu.edu, or Discord | [Security policy](https://github.com/haxtheweb/issues/blob/master/SECURITY.md) |

## Application security

Both backends keep one written set of security rules, mark each place in the code that enforces a rule, and test every fix. The rules are identical in haxcms-php and haxcms-nodejs.

| Control | Answer | Evidence |
| --- | --- | --- |
| Secure development rules | A public list of security invariants (sessions, routes, sanitizing, outbound requests, paths, uploads, process execution, headers, rate limits, installs, exports, plugins) that every change must keep. A change that weakens a rule needs a matching test change. | [SECURITY-AUDIT.md (Node)](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md), [SECURITY-AUDIT.md (PHP)](https://github.com/haxtheweb/haxcms-php/blob/master/SECURITY-AUDIT.md) |
| Recurring security review | A monthly security best-practices audit of create, haxcms-nodejs, haxcms-php, webcomponents and HAXiam. Each fix ships with a regression test. Penn State’s student Cyber Security club (CCSO) has run two formal long-form audits of the ecosystem, which found and fixed 30 vulnerabilities over two years; the next is planned for early 2027. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Static analysis | CodeQL on every pull request and nightly; PHPStan on haxcms-php; ESLint security rules as a blocking check. | [codeql-analysis.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/codeql-analysis.yml), [phpstan.yml](https://github.com/haxtheweb/haxcms-php/blob/master/.github/workflows/phpstan.yml) |
| Fuzz and mutation testing | Nightly fuzzing and scheduled mutation testing on both backends. | [fuzz-nightly.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/fuzz-nightly.yml) |
| API contract tests | Every v1 route is tested against its OpenAPI spec, including the full authentication matrix and SSRF cases. The two backends share one spec. | [backend-parity.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/backend-parity.yml) |
| Input sanitizing (XSS) | Every content write (page saves, outline saves, imports) passes a DOMPurify policy: no script, style, svg or event handlers, an allowlist of URL schemes, and sandboxed iframes. | [SECURITY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY.md) |
| Content-Security-Policy | A nonce per request; no `unsafe-inline` for scripts. Documented exceptions: `unsafe-eval` (required by bundled libraries) and inline styles. | [SECURITY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY.md) |
| Framing | Not restricted by default, because HAX sites are embedded in LMS and portal tools. Operators can restrict it with `frame-ancestors`. | [SECURITY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY.md) |
| Outbound requests (SSRF) | Every fetch of a user-supplied URL goes through one guarded function: scheme allowlist, every resolved IP checked, redirects re-checked, size caps. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| File uploads | Authenticated before anything is written; size caps; extensions allowlisted and checked against file contents; archives inflated under byte, ratio and entry limits. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Path traversal | Null-byte and `..` rejection plus a real-path containment check on every read and write. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Command execution | Child processes take argument arrays, never shell strings; git messages, branches and remotes are validated. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Denial of service | Request bodies, URLs, YAML and uploads are size-capped. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Version disclosure | The running version is never shown to unauthenticated visitors. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Supply-chain health | OpenSSF Scorecard runs weekly on each repository. | [ossf\_scorecard.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/ossf_scorecard.yml) |

## Authentication, authorization and accounting

Standalone HAXcms has its own sign-in for a single administrator; multi-tenant deployments (HAXiam) use the institution’s identity provider instead. Built-in multi-factor sign-in and role-based permissions are not in place yet.

| Control | Answer | Evidence |
| --- | --- | --- |
| Institutional SSO | HAXiam deployments sign users in through the institution’s identity provider (for example Microsoft Entra ID at Penn State). Single sign-on is configured by the host. | [HAXiam v2](https://github.com/haxtheweb/issues/issues/3512) |
| Password storage | scrypt hashes (Node) and PHP `password_hash` (PHP). The install never uses a default password; the first password is handed off once through a file only the server can read. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Sessions | Signed JWTs (HS256 only). Refresh tokens rotate on every use, only their hashes are stored, and a reused token revokes its whole family. The refresh cookie is HttpOnly. Access tokens last 15 minutes; refresh tokens last 24 hours, with a 30-second grace window for the previous token so multiple tabs don’t sign each other out. Same values on both backends. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| API authorization | Each route’s security requirement comes from the OpenAPI spec and fails closed to signed-in. Every write route needs a bearer token plus a user or site token. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Brute-force protection | Sign-in attempts are throttled per IP and username, and per username after 20 failures in the window; same limits on both backends. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Account recovery | One-time sign-in links can be created only by someone with server file access (CLI), never over the web. Only a hash of the link is stored. | [#2854](https://github.com/haxtheweb/issues/issues/2854) |
| Multi-factor | Not built into standalone HAXcms yet. Passkeys and step-up re-authentication for sensitive settings are planned. HAXiam deployments inherit the identity provider’s MFA. | [#3505](https://github.com/haxtheweb/issues/issues/3505) |
| Roles and permissions | Standalone HAXcms has one administrator role. HAXiam adds per-site sharing. A role model (content editor, site editor, admin) is planned, not built. | [#2479](https://github.com/haxtheweb/issues/issues/2479) |
| Change history | Every content change is a git commit. Commit messages carry the operation and whether a person or an agent made it, shown in the page history panel. | [#3191](https://github.com/haxtheweb/issues/issues/3191) |
| Server logging | An optional logging plugin records server-side errors and warnings, with an admin review screen. Off by default. Access logs come from the host’s web server. | [haxcms-plugins](https://github.com/haxtheweb/haxcms-plugins) |
| Agent access (MCP) | Agent tool access is set per deployment. Managed (HAXiam) deployments default it to off; others default to read-only. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |

## Data handling and privacy

HAX keeps all data on the host’s own disk as plain files, and learner activity stays in the learner’s browser. Encryption in transit and at rest is provided by the host.

| Control | Answer | Evidence |
| --- | --- | --- |
| Data stored | Site content (HTML pages, `site.json`, uploaded files) and instance settings (accounts, API keys, sessions) as files on the host. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Learner data | Learner progress and answers (xAPI-style statements) are kept in the learner’s own browser storage. They are not sent to the HAX server. | [#3459](https://github.com/haxtheweb/issues/issues/3459) |
| Student records (FERPA) | HAX stores no student records on the server by default. A host that adds an LRS, LTI or other integration is responsible for that data. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Secrets at rest | Keys, salts, API keys and sign-in link hashes are written to files readable only by the server account (0600). | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Encryption in transit and at rest | Provided by the host (TLS on the web server, disk encryption). HAXcms works with either. | Host |
| Private configuration | The config folder, archived sites, dotfiles and `.git` are never served over the web. Per-site private settings, such as publishing destinations and plugin records, are stored at the system level outside the site folder, and never contain credentials. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Unpublished pages | Served to no one without signing in, in any format (HTML, Markdown, JSON). | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md) |
| Third-party embeds and consent | Embeds that would contact a third party (YouTube, Google services) wait for the visitor’s consent. Fonts are served locally rather than from Google. | Release 26.12.0 |
| Component CDN | Browsers load HAX components from the HAX CDN unless the host serves them itself. The HAX CDN is a Penn State service hosted on Amazon Web Services, with a fallback on a separate Penn State cluster. No user or content data is sent to it. Its public health is at [status.hax.cloud](https://status.hax.cloud). | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Export and portability | A site is a folder that can be downloaded, moved or published anywhere at any time. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Retention and deletion | Content persists until the site is deleted. Git history and backups follow the host’s own retention policy. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |

## Change management and vulnerability handling

Every change goes through a reviewed pull request with blocking tests, and vulnerabilities are reported privately and acknowledged within 3 business days. Publishing from CI with signed provenance is in progress.

| Control | Answer | Evidence |
| --- | --- | --- |
| Code review | Every change lands through a pull request reviewed by a maintainer. Workflow files and releases have code owners. | [GOVERNANCE.md](https://github.com/haxtheweb/issues/blob/master/GOVERNANCE.md) |
| Blocking checks | Unit, API-contract and parity tests, ESLint, CodeQL, colour-contrast and accessibility checks, and dependency licenses must pass before merge. | [AGENTS.md (Node)](https://github.com/haxtheweb/haxcms-nodejs/blob/main/AGENTS.md) |
| Backend parity | The two backends share one OpenAPI contract; golden snapshots and a nightly harness check they behave the same. | [parity-nightly.yml](https://github.com/haxtheweb/create/blob/main/.github/workflows/parity-nightly.yml) |
| Upgrade testing | Each release tag upgrades one fixture site per year (2021 to 2026) on both backends and the CLI, and runs the author operations on each. | [old-sites-weekly.yml](https://github.com/haxtheweb/create/blob/main/.github/workflows/old-sites-weekly.yml) |
| Release cadence | Calendar versions (year.month.patch). Security fixes ship as point releases. | [Security policy](https://github.com/haxtheweb/issues/blob/master/SECURITY.md) |
| Vulnerability reporting | Private GitHub security advisories, hax@psu.edu or Discord. Acknowledged within 3 business days; triaged within 10. Safe harbor for good-faith research. | [Security policy](https://github.com/haxtheweb/issues/blob/master/SECURITY.md) |
| Incident response | Severity levels SEV1 to SEV3, a response flow, coordinated disclosure after the fix, and a blameless post-incident review for SEV1 and SEV2. | [INCIDENT\_RESPONSE.md](https://github.com/haxtheweb/issues/blob/master/INCIDENT_RESPONSE.md) |
| Patch notification | Release notes, published advisories, a Discord announcement and a note on haxtheweb.org when site owners must act. | [INCIDENT\_RESPONSE.md](https://github.com/haxtheweb/issues/blob/master/INCIDENT_RESPONSE.md) |
| Front-end patching | The public CDN always serves the latest build, so sites loading HAX from it get front-end fixes without republishing. | [Security policy](https://github.com/haxtheweb/issues/blob/master/SECURITY.md) |
| Server upgrades | No self-updating over the web. Hosts upgrade with the CLI or the PHP upgrader. | [#1768](https://github.com/haxtheweb/issues/issues/1768) |
| Service health | The project's hosted services (component CDN and hax.cloud sites) are checked every 15 minutes, with uptime and incidents public. HAXcms also has a signed-in system status endpoint for hosts. | [status.hax.cloud](https://status.hax.cloud) |
| Release integrity | Release checksums and a CycloneDX SBOM per release. Moving npm publishing into CI with trusted publishing and signed provenance is in progress. | [#3543](https://github.com/haxtheweb/issues/issues/3543), [sbom.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/sbom.yml) |

## Third parties, dependencies and licensing

HAX’s only third parties are its open source dependencies and services a host chooses to connect. Dependencies are scanned, license-checked and updated on a schedule.

| Control | Answer | Evidence |
| --- | --- | --- |
| Subprocessors | None operated by the project. Integrations (video services, LTI, publishing targets) are connected by the host and follow those services’ terms. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |
| Dependency vulnerabilities | Nightly dependency audit (npm and Composer) opens a fix PR when something is out of date or insecure. Renovate keeps dependencies current. | [dependency-audit.yml](https://github.com/haxtheweb/create/blob/main/.github/workflows/dependency-audit.yml), [renovate.json](https://github.com/haxtheweb/haxcms-nodejs/blob/main/renovate.json) |
| Bundled front-end code | The compiled front end in each backend comes from one release build; a nightly job lists stale compiled assets and any vulnerable bundled package. | [ubiquity-assets.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/ubiquity-assets.yml) |
| Software bill of materials | A CycloneDX SBOM is generated for each release. | [sbom.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/sbom.yml) |
| License compliance | A blocking check on any dependency change refuses GPL, AGPL, SSPL, BUSL and unknown licenses; a weekly sweep checks the whole tree and the Apache-2.0 license itself. | [license-check.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/license-check.yml), [dependency-license.yml](https://github.com/haxtheweb/haxcms-php/blob/master/.github/workflows/dependency-license.yml) |
| Contributor terms | Contributors sign a CLA before their code is merged. | [cla.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/cla.yml) |
| Plugins | Plugin code loads only from plugin folders on the server, and only when enabled. Each plugin declares whether it can be turned on for the whole system, per site, or both, and the server refuses anything else. Shared deployments (HAXiam) keep an allowed list of plugins site owners may turn on. Uploaded or beamed sites cannot bring plugins from unsigned sources. | [SECURITY-AUDIT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/SECURITY-AUDIT.md), [#3449](https://github.com/haxtheweb/issues/issues/3449) |
| AI | HAX does not need AI to operate, and no CI job depends on it. Agent tools (MCP) are opt-in per deployment. | [PRIVACY.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md) |

## Accessibility

HAX targets WCAG 2.2 AA, and its two [accessibility conformance reports (VPAT 2.5Rev WCAG)](VPAT.md) answer the HECVAT’s accessibility questions: one for the HAXcms editor and one for published site output. Both are stamped with the same release version as this document.

- Colour-contrast and axe accessibility checks block pull requests.
- Accessibility, security and translation passes across the ecosystem run at least monthly; see Evaluation methods in the [VPAT](VPAT.md).
- Each backend publishes an accessibility statement: [ACCESSIBILITY-STATEMENT.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/ACCESSIBILITY-STATEMENT.md).
- The move to WCAG 2.2 AA was made in [#3522](https://github.com/haxtheweb/issues/issues/3522).

## Left for the host to answer

These HECVAT sections depend on who runs HAX, so the institution or provider completes them.

| Section | What the host answers |
| --- | --- |
| Datacenter and hosting | Where servers run, physical security, cloud provider |
| Network and firewalls | Firewalls, intrusion detection, network segmentation |
| Encryption | TLS configuration, disk encryption, key management |
| Identity | Identity provider, MFA policy, account provisioning and removal |
| Backups and disaster recovery | Backup schedule, restore testing, recovery time and point objectives |
| Business continuity | Continuity plan, staffing, support hours |
| Logging and monitoring | Access logs, retention, alerting |
| Staff and policy | Background checks, security training, information security policies |
| Data location and retention | Where data is stored and for how long |
| Incident response (host side) | The host’s own process; HAX’s covers its software |

## Open gaps and upkeep

These are the answers a reviewer will mark as not yet in place:

- **Multi-factor sign-in** for standalone HAXcms ([#3505](https://github.com/haxtheweb/issues/issues/3505)).
- **Role-based permissions** beyond one administrator ([#2479](https://github.com/haxtheweb/issues/issues/2479)).
- **Signed provenance on npm packages** and signed release tags ([#3543](https://github.com/haxtheweb/issues/issues/3543), [#3470](https://github.com/haxtheweb/issues/issues/3470)).
- **Next external audit.** The third formal audit by Penn State’s Cyber Security club (CCSO) is planned for early 2027.
- **Penetration test.** No commercial third-party test yet. Coverage comes from the CCSO audits, the monthly internal audits and nightly fuzzing.

Each release regenerates the evidence links, re-checks every answer against main, and stamps this document and the two accessibility reports with the release version. The answers then go into the official HECVAT 4 spreadsheet, which this document maps onto by section; the spreadsheet’s question IDs are filled in at that step. This document is reviewed at least yearly.
