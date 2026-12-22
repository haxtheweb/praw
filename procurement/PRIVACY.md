# HAX privacy and data-processing statement

HAX 26.12.0 · checked against main on 22 December 2026 · maintained by the HAXTheWeb project

HAX is self-hosted open source software. Whoever runs it (an institution, or a provider on its behalf) holds and controls all the data. The HAXTheWeb project does not receive, host or process anyone's site content, accounts or learner data, so it signs no data processing agreement and is not a FERPA "school official". The host or provider is.

## Roles

| Role | Who | What they decide |
| --- | --- | --- |
| Data controller (GDPR) and owner of education records (FERPA) | The institution that runs HAX | What is collected, who can see it, how long it is kept, where it is hosted |
| Processor / school official under contract | A provider that hosts HAX for an institution, if any | Bound by its contract with the institution |
| Software maintainer | The HAXTheWeb project (Penn State) | Writes the software; holds none of the data |

## What HAX stores, and where

| Data | Where it lives | Notes |
| --- | --- | --- |
| Site content: pages, outline, uploaded files | Plain files on the host's server, in each site's folder | No database. The host can read, back up, export or delete it at any time. |
| Accounts and settings | The instance's config folder on the host's server | Passwords are stored as scrypt (Node) or PHP `password_hash` hashes, never in plain text. Multi-tenant deployments (HAXiam) sign people in through the institution's identity provider instead. |
| Private per-site settings (publishing destinations, plugin records) | The host's system config folder, outside the site folder | Never served over the web; never holds credentials. |
| Learner progress and answers (xAPI-style statements) | The learner's own browser (IndexedDB) | Not sent to the HAX server. A host that adds a learning record store or LTI integration is responsible for that data. |
| Browser preferences and consent choices | The visitor's own browser storage | Listed and cleared from My Settings. |

Source: [PRIVACY.md (haxcms-nodejs)](https://github.com/haxtheweb/haxcms-nodejs/blob/main/PRIVACY.md), [PRIVACY.md (haxcms-php)](https://github.com/haxtheweb/haxcms-php/blob/master/PRIVACY.md), [user preferences](https://github.com/haxtheweb/webcomponents/blob/master/elements/utils/lib/user-preferences.js).

## Cookies and browser storage

| Name | Set by | Purpose | Lifetime |
| --- | --- | --- | --- |
| `haxcms_refresh_token` | Both backends, on sign in | Keeps a signed-in editor signed in. HttpOnly, SameSite=Lax. Only its hash is stored on the server, and it rotates on every use. | 24 hours |
| Access token | The editor, in the browser | Authorizes editor requests while signed in | 15 minutes, renewed while in use |
| `hax.consent` and other preferences | Browser storage (no cookie) | Remembers a visitor's consent choices and display settings | Until the visitor clears them |

HAX sets no tracking or advertising cookies. Site visitors who never sign in get no HAX cookie.

## GDPR

- **No telemetry.** HAX ships no analytics and does not track site visitors.
- **Consent before third parties.** Embeds that would contact a third party (YouTube, Vimeo, Google Maps, GitHub, other iframes, the browser speech service) are held back until the visitor allows that service. Google Analytics is an optional plugin, and when a site turns it on, a consent bar asks first; Allow and Don't allow carry the same weight. ([hax-consent](https://github.com/haxtheweb/webcomponents/blob/master/elements/utils/lib/hax-consent.js), [hax-consent-gate](https://github.com/haxtheweb/webcomponents/tree/master/elements/hax-consent-gate))
- **Fonts.** Every font HAX's design system, themes and components name is shipped in HAX's own build and served from the host or the HAX CDN, not from Google. A blocking check fails any change that names a font HAX does not ship. Only a custom theme a host writes itself, naming some other Google font, would load it from Google. ([fonts.js](https://github.com/haxtheweb/webcomponents/blob/master/elements/d-d-d/lib/fonts.js), [fonts-check.mjs](https://github.com/haxtheweb/webcomponents/blob/master/scripts/fonts-check.mjs))
- **Component CDN.** Browsers load HAX's components from the HAX CDN unless the host serves them itself. The HAX CDN is a Penn State service hosted on Amazon Web Services, with a fallback on a separate Penn State cluster. The request carries the visitor's IP address, like any web request; no content or account data is sent. A host that wants no outside requests serves the components from its own server.
- **Data subject requests** (access, correction, deletion, portability) go to the host. Content is plain files, so the host can find, export or delete a person's data directly. A site can be downloaded as a folder at any time.
- **Data location and transfers** are wherever the host runs HAX.

## FERPA

HAX stores no student records on the server by default: learner progress stays in the learner's browser. Content an instructor writes, and any student work a course collects through an added integration, are the institution's records under its own FERPA policy. Where a provider hosts HAX, the institution's contract with that provider makes it a school official.

## COPPA

HAX collects no personal information from site visitors. A host that publishes a site aimed at children under 13, or adds a plugin that collects data from visitors, is responsible for COPPA compliance for that site.

## Third parties a host may turn on

| What | When it contacts a third party |
| --- | --- |
| Video and media embeds (YouTube, Vimeo, others) | Only after the visitor allows that service |
| Optional media plugins (Flickr, Giphy, Unsplash, NASA images, Sketchfab and others) | When an editor searches them while editing; several need the host's own API key |
| Google Analytics plugin | Only after the visitor allows it |
| Publishing destinations (GitHub Pages, Surge and others) | When an editor publishes |
| Sign-in through an identity provider (HAXiam) | Under the institution's agreement with that provider |
| Agent tools (MCP) | Off in managed deployments; read-only by default elsewhere; set per deployment |

## Retention

Content stays until the host deletes the site. Git history and backups follow the host's own retention policy. The HAX software keeps no logs of visitors; access logs come from the host's web server.

## Related documents

- [Open source HECVAT](HECVAT.md): the data, privacy and security answers in the HECVAT's terms.
- [Security policy](https://github.com/haxtheweb/issues/blob/master/SECURITY.md) and [incident response](https://github.com/haxtheweb/issues/blob/master/INCIDENT_RESPONSE.md).

Questions: hax@psu.edu.
