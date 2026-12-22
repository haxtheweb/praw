# HAX license and third-party notices

HAX 26.12.0 · maintained by the HAXTheWeb project

## HAX's own license

Every HAX repository is licensed under the [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0). Copyright The Pennsylvania State University. There is no paid edition and no license key. Contributors sign a contributor license agreement before their code is merged ([cla.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/cla.yml)). Use of the HAX name and logo follows [TRADEMARK.md](https://github.com/haxtheweb/issues/blob/master/TRADEMARK.md).

## How third-party licenses are checked

- **On every pull request that changes dependencies**, a blocking check refuses GPL, AGPL, SSPL, BUSL and unknown licenses in webcomponents, haxcms-nodejs, haxcms-php and create ([license-check.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/license-check.yml), [dependency-license.yml](https://github.com/haxtheweb/haxcms-php/blob/master/.github/workflows/dependency-license.yml)).
- **Weekly**, the whole dependency tree and HAX's own Apache-2.0 license are checked again.
- **Each release** attaches a CycloneDX software bill of materials (`sbom.cdx.json`) to the GitHub release ([sbom.yml](https://github.com/haxtheweb/haxcms-nodejs/blob/main/.github/workflows/sbom.yml)).

## Dual-license elections and weak-copyleft notices

Where a dependency offers more than one license, HAX elects the permissive one, and LGPL libraries are used unmodified and replaceable. These are recorded per repository:

| Repository | Notices file | Highlights |
| --- | --- | --- |
| haxcms-nodejs | [NOTICES.md](https://github.com/haxtheweb/haxcms-nodejs/blob/main/NOTICES.md) | dompurify (MPL-2.0 OR Apache-2.0): Apache-2.0 elected. jszip (MIT OR GPL-3.0-or-later): MIT elected. libvips binaries used by sharp: LGPL-3.0-or-later. |
| haxcms-php | [NOTICES](https://github.com/haxtheweb/haxcms-php/blob/master/NOTICES) | dompdf and its font and SVG libraries, PHPWord and pdfparser: LGPL, with the prominent-use notice the LGPL requires. |
| webcomponents | [DUAL-LICENSE-SELECTIONS.md](https://github.com/haxtheweb/webcomponents/blob/master/DUAL-LICENSE-SELECTIONS.md) | Permissive elections for front-end dependencies offered under more than one license. |

License texts ship with each component: in `node_modules/<package>/` for the Node.js packages, in `system/backend/php/vendor/<package>/` for the PHP libraries, and beside each bundled front-end package in the built site.

## Release-wide component list

[notices/HAX-26.12.0-third-party.md](notices/HAX-26.12.0-third-party.md) lists every third-party component and its license, built by [`scripts/build-release-notices.mjs`](../scripts/build-release-notices.mjs) from each repository's release SBOM. A license the SBOM leaves out is looked up on the npm registry, or read from the package itself. For 26.12.0 **every component has a license recorded**:

| Repository | Third-party components | Source |
| --- | --- | --- |
| webcomponents (26.12.1) | 1,709, build and test tools included | Release SBOM for the list; licenses from the npm registry |
| haxcms-nodejs | 314 | Release SBOM |
| haxcms-php | 33 | Release SBOM |
| create | 356 | SBOM built from the v26.12.0 tag, which has no GitHub release yet |

From the next release, the webcomponents and create SBOMs carry the licenses themselves ([webcomponents#1889](https://github.com/haxtheweb/webcomponents/pull/1889), [create#253](https://github.com/haxtheweb/create/pull/253)).

Each release regenerates the list with `node scripts/build-release-notices.mjs --version <version>`.
