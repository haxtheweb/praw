# HAX export control statement

HAX 26.12.0 · maintained by the HAXTheWeb project

HAX is open source software published without restriction on further distribution: its source code is public on GitHub (https://github.com/haxtheweb) and its packages are public on npm, under the Apache-2.0 license. Under the US Export Administration Regulations (EAR), software that is "published" in this way, including by posting on internet sites available to the public, is not subject to the EAR ([15 CFR 734.7](https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-734/section-734.7)).

**Encryption.** HAX is not encryption software. It uses standard cryptography from the platforms it runs on (Node.js and PHP) to hash passwords and sign sign-in tokens. Published encryption source code is outside the EAR on the terms in 15 CFR 734.7(b) and 742.15(b); since BIS's rule effective 29 March 2021, publishers no longer report the URL of publicly available encryption source code to BIS or NSA unless it implements non-standard cryptography ([BIS: encryption items not subject to the EAR](https://www.bis.gov/learn-support/encryption-controls/encryption-items-not-subject-to-ear); [Goodwin summary of the 2021 rule](https://www.goodwinlaw.com/en/insights/publications/2021/03/03_31-spring-cleaning-us-department-of-commerce)). HAX implements no non-standard cryptography.

**What this does not cover.** A product that builds on HAX, or a hosted service that runs it, is assessed as a whole; including open source code does not by itself make another item publicly available (BIS, Note 2 on the page above). Hosting and providing services to sanctioned parties remain subject to other US rules regardless.

This statement describes the project's understanding of how the regulations apply to HAX. It is not legal advice; an institution's export control office makes its own determination.

Questions: hax@psu.edu.
