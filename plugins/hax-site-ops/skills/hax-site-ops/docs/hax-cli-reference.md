# HAX CLI Reference

Generated on 2026-12-01T06:30:00Z.

Command source:

```text
npx @haxtheweb/create
```

Important: use the `hax` command already on PATH (from `@haxtheweb/create`; in a parity run, the build under test). Only when none is installed, fall back to `npx @haxtheweb/create@<version>` with a pinned version. Never use `npx hax`; it resolves to the wrong npm package. This reference is a snapshot of `--help` output; `hax site --help` for the installed CLI wins, and `--content` handling is described in the `hax-site-building` skill (https://github.com/haxtheweb/create/blob/main/src/skills/hax-site-building/SKILL.md).

## @haxtheweb/create --help

```text
Usage: create [options] [command]

Options:
  --v                                 Verbose output
  --debug                             Output for developers
  --format <char>                     Output format; json (default), yaml
  --path <char>                       where to perform operation
  --name <char>                       name of the project/web component
  --npm-client <char>                 npm client to use (must be installed) npm,
                                      yarn, pnpm (default: "npm")
  --y                                 yes to all questions
  --skip                              skip frills like animations
  --quiet                             remove console logging
  --auto                              yes to all questions, alias of y
  --no-i                              prevent interactions / sub-process, good
                                      for scripting
  --agent                             mark changes as made by an AI agent in the
                                      site's history (same as HAX_ACTOR=agent)
  --to-file <char>                    redirect command output to a file
  --no-extras                         skip all extra / automatic command
                                      processing
  --root <char>                       root location to execute the command from
  --lang <char>                       Language for prompts and messages, e.g.
                                      es, fr, ja (defaults to your system
                                      language)
  --site-lang <char>                  Language of a new site, e.g. en, es,
                                      zh-CN, pt-BR (defaults to English)
  --org <char>                        organization for package.json
  --author <char>                     author for site / package.json
  --template <char>                   template type to use (compliant, minimal,
                                      training, monorepo)
  --writeHaxProperties                Write haxProperties for the element
  --no-docs                           in a monorepo, leave out the step that
                                      writes the element's docs data
                                      (lib/<tag>.docs.json) when it builds
  --force                             force creation even if name exists in
                                      registry
  --import-site <char>                URL of a site, or path to a local file, to
                                      import
  --import-structure <char>           import method to use:
                                      
pressbooksToSite
                                      
elmslnToSite
                                      
haxcmsToSite
                                      
notionToSite
                                      
gitbookToSite
                                      
evolutionToSite
                                      
ploneToSite
                                      
wordpressPagesToSite
                                      
drupalToSite
                                      
openstaxToSite
                                      
vitepressToSite
                                      
quartoToSite
                                      
htmlToSite
                                      
docxToSite
                                      
odtToSite
                                      
pdfToSite
                                      
pptxToSite
                                      
odpToSite
                                      
xlsxToSite
                                      
odsToSite
                                      
mdToSite
  --node-op <char>                    node operation to perform
  --item-id <char>                    node ID to operate on
  --domain <char>                     published domain name
  --cdn <char>                        site:build-static: where the front-end
                                      build comes from ("./" or an https
                                      address); default: ./ when the site ships
                                      build/, otherwise cdn.hax.cloud
  --out-dir <char>                    folder site:build-static writes the static
                                      site to (default: <site>-static beside the
                                      site)
  --title-scrape <char>               CSS Selector for `title` in resource
  --content-scrape <char>             CSS Selector for `body` in resource
  --content-format <char>             format of --content for node:add /
                                      node:edit: html (default), md, json, yaml
  --description <char>                description of the page (node:add /
                                      node:edit) or of the new site
  --items-import <char>               import items from a file / site
  --keep-ids                          with --items-import, keep each item's id
                                      when the site doesn't already use it
  --custom-theme-name <char>          custom theme name
  --custom-theme-template <char>      custom theme template; (options: base,
                                      starter, polaris-flex, polaris-sidebar)
  --skeleton-file <char>              path to a Kit file (skeleton JSON)
  --skeleton-machine-name <char>      Kit machine name (an installed Kit) to
                                      create a site from
  --choice <id=value>                 answer one of a Kit's questions as
                                      id=value (repeat for each; pages take a
                                      comma-separated list, yes/no questions
                                      take true or false) (default: {})
  --search <char>                     search query text or simple selector (for
                                      site:search)
  --search-field <char>               comma-separated fields for text search
                                      (title,slug,description,tags,content,all)
  --search-case-sensitive             case-sensitive text search
  --search-limit <char>               max number of site search matches to
                                      return
  --search-selector                   treat --search as a selector query (tag,
                                      tag[attr], tag[attr="value"], [attr])
  --search-mode <char>                search mode override (text or selector)
  --source <char>                     file or folder to add with
                                      site:files-upload, or the source directory
                                      or remote path for site:rsync
  --destination <char>                rsync destination directory or remote path
  --exclude <char>                    comma-separated patterns to exclude from
                                      rsync
  --dry-run                           perform rsync dry run
  --delete                            delete extraneous files from destination
  --repos <char...>                   repositories to clone
  --export-format <char>              export format for site:export (pdf, docx,
                                      epub, html, zip, markdown, skeleton)
  --revision-id <char>                revision ID for site:revisions
  --restore                           restore a revision (used with
                                      site:revisions)
  --target-path <char>                folder under files/ for site:files-upload
                                      (e.g. menus or photos/2026; made if
                                      missing)
  --file-uuid <char>                  file UUID for site:files-delete
                                      (site:list-files shows it)
  --file-path <char>                  file path (alternative to UUID) for
                                      files-delete
  --replace <char>                    replacement text for search-replace
  --confirm                           confirm destructive search-replace
                                      operation
  --destroy-confirm                   confirm removing matched text in
                                      search-replace
  --ttl <char>                        lifetime of a site:login-link (seconds, or
                                      10m / 1h); default 10m
  --user <char>                       HAXcms account for site:login-link
                                      (defaults to the site admin)
  --only <char>                       site:rebuild targets to rebuild, comma
                                      separated (rss, sitemap, search, llms,
                                      managed, skills, images)
  --count <char>                      number of pages for node:generate (default
                                      10, max 200)
  --rsync <char>                      rsync target to store with `hax alias add`
                                      (user@host:/path)
  --project                           with `hax alias add|remove`, use
                                      hax.aliases.yml in this folder instead of
                                      ~/.haxtheweb/aliases.yml
  -V, --version                       output the version number
  --title <char>                      title of the page (node:add / node:edit)
                                      or of the new site
  --content <char>                    page content for node:add / node:edit: a
                                      URL (http:// or https://) is fetched, an
                                      existing file path is read, anything else
                                      is inline HTML
  --slug <char>                       Path (slug)
  --published <char>                  Publishing status
  --tags <char>                       Tags
  --parent <char>                     Parent
  --order <char>                      Order
  --theme <char>                      Theme
  --hide-in-menu <char>               Hide in menu
  --move <char>                       Move among siblings: up, down, indent or
                                      outdent
  --locked <char>                     Locked (true or false); a locked page
                                      can't be changed until it is unlocked
  -h, --help                          display help for command

Commands:
  start                               Select which hax sub-program to run
  update [options]                    hax cli self update
  serve                               Launch HAXsite in development mode
                                      (http://localhost)
  site [options] [action]             create or administer a HAXsite
  wc|webcomponent [options] [action]  Create Lit based web components, with HAX
                                      recommendations
  audit [options] [type]              Audits for HAX compliance: DDD design
                                      system (default), HAX schemas,
                                      translatable text, or all of them
  party [options] [action]            Party time! Join the HAX community and get
                                      involved!
  skills [options] [action] [name]    List and install bundled agent skills for
                                      HAX ecosystem agents
  platform [options] [action]         Check, upgrade or verify the HAXcms
                                      install here
  list [options]                      List every command, action and option
                                      (--format json for tools and agents)
  alias [options] [action] [name]     List, add and remove named sites (aliases)
                                      for `hax @name ...`
  completion [shell]                  Print a shell completion script
  help [command]                      display help for command
```

## @haxtheweb/create site --help

```text
Usage: create site [options] [action]

create or administer a HAXsite

Arguments:
  action                          Actions to perform on site include:
                                  
start - Launch site in browser
                                  (http://localhost)
                                  
serve - Launch site in development mode
                                  
node:stats - Node Stats / data
                                  
node:add - Add a new page
                                  
node:edit - Edit a page
                                  
node:delete - Delete a page
                                  
node:generate - Generate placeholder pages
                                  
site:stats - Site Status / stats
                                  
site:items - Site items
                                  
site:items-import - Import items (JOS /
                                  site.json)
                                  
site:list-files - List site files
                                  
site:files-upload - Add a file or folder of
                                  files to files/
                                  
site:files-delete - Delete a file from files/
                                  by its UUID
                                  
site:search - Search site content
                                  
site:tags - List site tags
                                  
site:blocks - List site block usage
                                  
site:analytics - Site analytics metadata
                                  
site:revisions - List or restore item
                                  revisions
                                  
site:validate - Validate site structure and
                                  content
                                  
site:rebuild - Rebuild generated files
                                  (feeds, sitemap, search, llms.txt)
                                  
site:archive - Archive the whole site to a
                                  .tar.gz
                                  
site:restore - Restore the site from an
                                  archive
                                  
site:logs - Show recent CLI log entries
                                  
site:list - List sites in this folder
                                  
site:export - Export site in a format
                                  
site:theme - Change theme
                                  
site:element - Add new Lit component to
                                  custom/src
                                  
site:html - Full site as HTML
                                  
site:md - Full site as Markdown
                                  
site:schema - Full site as HAXElementSchema
                                  
site:skeleton-export - Export site as a Kit
                                  
site:skeleton-install - Install a Kit
                                  
site:sync - Sync git repo
                                  
site:rsync - Rsync site to remote/local
                                  directory
                                  
site:build-static - Build for a static host
                                  (every page with its metadata and text)
                                  
site:surge - Publish site to Surge.sh
                                  
site:netlify - Publish site to Netlify
                                  
site:vercel - Publish site to Vercel
                                  
site:login-link - Generate a one-time login
                                  link (forgot password)
                                  
setup:github-actions - Setup GitHub Actions
                                  deployment
                                  
setup:gitlab-ci - Setup GitLab CI deployment
                                  
setup:replit - Setup Replit configuration
                                  
issue:general - Issue: Submit an issue or
                                  suggestion
                                  
issue:theme - Issue: Suggest custom theme
                                  

Options:
  --v                             Verbose output
  --debug                         Output for developers
  --format <char>                 Output format; json (default), yaml
  --path <char>                   where to perform operation
  --npm-client <char>             npm client to use (must be installed) npm,
                                  yarn, pnpm (default: "npm")
  --y                             yes to all questions
  --skip                          skip frills like animations
  --quiet                         remove console logging
  --auto                          yes to all questions, alias of y
  --no-i                          prevent interactions / sub-process, good for
                                  scripting
  --agent                         mark changes as made by an AI agent in the
                                  site's history (same as HAX_ACTOR=agent)
  --to-file <char>                redirect command output to a file
  --no-extras                     skip all extra / automatic command processing
  --root <char>                   root location to execute the command from
  --import-site <char>            URL of a site, or path to a local file, to
                                  import
  --import-structure <char>       import method to use:
                                  
pressbooksToSite
                                  
elmslnToSite
                                  
haxcmsToSite
                                  
notionToSite
                                  
gitbookToSite
                                  
evolutionToSite
                                  
ploneToSite
                                  
wordpressPagesToSite
                                  
drupalToSite
                                  
openstaxToSite
                                  
vitepressToSite
                                  
quartoToSite
                                  
htmlToSite
                                  
docxToSite
                                  
odtToSite
                                  
pdfToSite
                                  
pptxToSite
                                  
odpToSite
                                  
xlsxToSite
                                  
odsToSite
                                  
mdToSite
  --name <char>                   name of the site (when creating a new one)
  --domain <char>                 published domain name
  --cdn <char>                    site:build-static: where the front-end build
                                  comes from ("./" or an https address);
                                  default: ./ when the site ships build/,
                                  otherwise cdn.hax.cloud
  --out-dir <char>                folder site:build-static writes the static
                                  site to (default: <site>-static beside the
                                  site)
  --node-op <char>                node operation to perform
  --title-scrape <char>           CSS Selector for `title` in resource
  --content-scrape <char>         CSS Selector for `body` in resource
  --content-format <char>         format of --content for node:add / node:edit:
                                  html (default), md, json, yaml
  --description <char>            description of the page (node:add / node:edit)
                                  or of the new site
  --items-import <char>           import items from a file / site
  --keep-ids                      with --items-import, keep each item's id when
                                  the site doesn't already use it
  --custom-theme-name <char>      custom theme name
  --custom-theme-template <char>  custom theme template (options: base, starter,
                                  polaris-flex, polaris-sidebar)
  --skeleton-file <char>          path to a Kit file (skeleton JSON)
  --skeleton-machine-name <char>  Kit machine name (an installed Kit) to create
                                  a site from
  --choice <id=value>             answer one of a Kit's questions as id=value
                                  (repeat for each; pages take a comma-separated
                                  list, yes/no questions take true or false)
                                  (default: {})
  --search <char>                 search query text or simple selector
  --search-field <char>           comma-separated fields for text search
                                  (title,slug,description,tags,content,all)
  --search-case-sensitive         case-sensitive text search
  --search-limit <char>           max number of site search matches to return
  --search-selector               treat --search as a selector query (tag,
                                  tag[attr], tag[attr="value"], [attr])
  --search-mode <char>            search mode override (text or selector)
  --source <char>                 file or folder to add with site:files-upload,
                                  or the source directory or remote path for
                                  site:rsync
  --destination <char>            rsync destination directory or remote path
  --exclude <char>                comma-separated patterns to exclude from rsync
  --dry-run                       perform rsync dry run
  --delete                        delete extraneous files from destination
  --export-format <char>          export format for site:export (pdf, docx,
                                  epub, html, zip, markdown, skeleton)
  --revision-id <char>            revision ID for site:revisions
  --restore                       restore a revision (used with site:revisions)
  --target-path <char>            folder under files/ for site:files-upload
                                  (e.g. menus or photos/2026; made if missing)
  --file-uuid <char>              file UUID for site:files-delete
                                  (site:list-files shows it)
  --file-path <char>              file path (alternative to UUID) for
                                  files-delete
  --replace <char>                replacement text for search-replace
  --confirm                       confirm destructive search-replace operation
  --destroy-confirm               confirm removing matched text in
                                  search-replace
  --ttl <char>                    lifetime of a site:login-link (seconds, or 10m
                                  / 1h); default 10m
  --user <char>                   HAXcms account for site:login-link (defaults
                                  to the site admin)
  --only <char>                   site:rebuild targets to rebuild, comma
                                  separated (rss, sitemap, search, llms,
                                  managed, skills, images)
  --count <char>                  number of pages for node:generate (default 10,
                                  max 200)
  --rsync <char>                  rsync target to store with `hax alias add`
                                  (user@host:/path)
  --project                       with `hax alias add|remove`, use
                                  hax.aliases.yml in this folder instead of
                                  ~/.haxtheweb/aliases.yml
  -V, --version                   output the version number
  --title <char>                  title of the page (node:add / node:edit) or of
                                  the new site
  --content <char>                page content for node:add / node:edit: a URL
                                  (http:// or https://) is fetched, an existing
                                  file path is read, anything else is inline
                                  HTML
  --slug <char>                   Path (slug)
  --published <char>              Publishing status
  --tags <char>                   Tags
  --parent <char>                 Parent
  --order <char>                  Order
  --theme <char>                  Theme
  --hide-in-menu <char>           Hide in menu
  --move <char>                   Move among siblings: up, down, indent or
                                  outdent
  --locked <char>                 Locked (true or false); a locked page can't be
                                  changed until it is unlocked
  -h, --help                      display help for command

Manage files/ (keeps files.json and the upload checks; do not copy files in by hand):
  hax site site:list-files --format json --y --no-i
  hax site site:files-upload --source ./menu.pdf --y --no-i
  hax site site:files-upload --source ./photos --y --no-i
  hax site site:files-upload --source ./menu.pdf --target-path menus --y --no-i
  hax site site:files-delete --file-uuid <uuid> --y --no-i
```

## @haxtheweb/create site --root . --help

```text
Usage: create site [options] [action]

create or administer a HAXsite

Arguments:
  action                          Actions to perform on site include:
                                  
start - Launch site in browser
                                  (http://localhost)
                                  
serve - Launch site in development mode
                                  
node:stats - Node Stats / data
                                  
node:add - Add a new page
                                  
node:edit - Edit a page
                                  
node:delete - Delete a page
                                  
node:generate - Generate placeholder pages
                                  
site:stats - Site Status / stats
                                  
site:items - Site items
                                  
site:items-import - Import items (JOS /
                                  site.json)
                                  
site:list-files - List site files
                                  
site:files-upload - Add a file or folder of
                                  files to files/
                                  
site:files-delete - Delete a file from files/
                                  by its UUID
                                  
site:search - Search site content
                                  
site:tags - List site tags
                                  
site:blocks - List site block usage
                                  
site:analytics - Site analytics metadata
                                  
site:revisions - List or restore item
                                  revisions
                                  
site:validate - Validate site structure and
                                  content
                                  
site:rebuild - Rebuild generated files
                                  (feeds, sitemap, search, llms.txt)
                                  
site:archive - Archive the whole site to a
                                  .tar.gz
                                  
site:restore - Restore the site from an
                                  archive
                                  
site:logs - Show recent CLI log entries
                                  
site:list - List sites in this folder
                                  
site:export - Export site in a format
                                  
site:theme - Change theme
                                  
site:element - Add new Lit component to
                                  custom/src
                                  
site:html - Full site as HTML
                                  
site:md - Full site as Markdown
                                  
site:schema - Full site as HAXElementSchema
                                  
site:skeleton-export - Export site as a Kit
                                  
site:skeleton-install - Install a Kit
                                  
site:sync - Sync git repo
                                  
site:rsync - Rsync site to remote/local
                                  directory
                                  
site:build-static - Build for a static host
                                  (every page with its metadata and text)
                                  
site:surge - Publish site to Surge.sh
                                  
site:netlify - Publish site to Netlify
                                  
site:vercel - Publish site to Vercel
                                  
site:login-link - Generate a one-time login
                                  link (forgot password)
                                  
setup:github-actions - Setup GitHub Actions
                                  deployment
                                  
setup:gitlab-ci - Setup GitLab CI deployment
                                  
setup:replit - Setup Replit configuration
                                  
issue:general - Issue: Submit an issue or
                                  suggestion
                                  
issue:theme - Issue: Suggest custom theme
                                  

Options:
  --v                             Verbose output
  --debug                         Output for developers
  --format <char>                 Output format; json (default), yaml
  --path <char>                   where to perform operation
  --npm-client <char>             npm client to use (must be installed) npm,
                                  yarn, pnpm (default: "npm")
  --y                             yes to all questions
  --skip                          skip frills like animations
  --quiet                         remove console logging
  --auto                          yes to all questions, alias of y
  --no-i                          prevent interactions / sub-process, good for
                                  scripting
  --agent                         mark changes as made by an AI agent in the
                                  site's history (same as HAX_ACTOR=agent)
  --to-file <char>                redirect command output to a file
  --no-extras                     skip all extra / automatic command processing
  --root <char>                   root location to execute the command from
  --import-site <char>            URL of a site, or path to a local file, to
                                  import
  --import-structure <char>       import method to use:
                                  
pressbooksToSite
                                  
elmslnToSite
                                  
haxcmsToSite
                                  
notionToSite
                                  
gitbookToSite
                                  
evolutionToSite
                                  
ploneToSite
                                  
wordpressPagesToSite
                                  
drupalToSite
                                  
openstaxToSite
                                  
vitepressToSite
                                  
quartoToSite
                                  
htmlToSite
                                  
docxToSite
                                  
odtToSite
                                  
pdfToSite
                                  
pptxToSite
                                  
odpToSite
                                  
xlsxToSite
                                  
odsToSite
                                  
mdToSite
  --name <char>                   name of the site (when creating a new one)
  --domain <char>                 published domain name
  --cdn <char>                    site:build-static: where the front-end build
                                  comes from ("./" or an https address);
                                  default: ./ when the site ships build/,
                                  otherwise cdn.hax.cloud
  --out-dir <char>                folder site:build-static writes the static
                                  site to (default: <site>-static beside the
                                  site)
  --node-op <char>                node operation to perform
  --title-scrape <char>           CSS Selector for `title` in resource
  --content-scrape <char>         CSS Selector for `body` in resource
  --content-format <char>         format of --content for node:add / node:edit:
                                  html (default), md, json, yaml
  --description <char>            description of the page (node:add / node:edit)
                                  or of the new site
  --items-import <char>           import items from a file / site
  --keep-ids                      with --items-import, keep each item's id when
                                  the site doesn't already use it
  --custom-theme-name <char>      custom theme name
  --custom-theme-template <char>  custom theme template (options: base, starter,
                                  polaris-flex, polaris-sidebar)
  --skeleton-file <char>          path to a Kit file (skeleton JSON)
  --skeleton-machine-name <char>  Kit machine name (an installed Kit) to create
                                  a site from
  --choice <id=value>             answer one of a Kit's questions as id=value
                                  (repeat for each; pages take a comma-separated
                                  list, yes/no questions take true or false)
                                  (default: {})
  --search <char>                 search query text or simple selector
  --search-field <char>           comma-separated fields for text search
                                  (title,slug,description,tags,content,all)
  --search-case-sensitive         case-sensitive text search
  --search-limit <char>           max number of site search matches to return
  --search-selector               treat --search as a selector query (tag,
                                  tag[attr], tag[attr="value"], [attr])
  --search-mode <char>            search mode override (text or selector)
  --source <char>                 file or folder to add with site:files-upload,
                                  or the source directory or remote path for
                                  site:rsync
  --destination <char>            rsync destination directory or remote path
  --exclude <char>                comma-separated patterns to exclude from rsync
  --dry-run                       perform rsync dry run
  --delete                        delete extraneous files from destination
  --export-format <char>          export format for site:export (pdf, docx,
                                  epub, html, zip, markdown, skeleton)
  --revision-id <char>            revision ID for site:revisions
  --restore                       restore a revision (used with site:revisions)
  --target-path <char>            folder under files/ for site:files-upload
                                  (e.g. menus or photos/2026; made if missing)
  --file-uuid <char>              file UUID for site:files-delete
                                  (site:list-files shows it)
  --file-path <char>              file path (alternative to UUID) for
                                  files-delete
  --replace <char>                replacement text for search-replace
  --confirm                       confirm destructive search-replace operation
  --destroy-confirm               confirm removing matched text in
                                  search-replace
  --ttl <char>                    lifetime of a site:login-link (seconds, or 10m
                                  / 1h); default 10m
  --user <char>                   HAXcms account for site:login-link (defaults
                                  to the site admin)
  --only <char>                   site:rebuild targets to rebuild, comma
                                  separated (rss, sitemap, search, llms,
                                  managed, skills, images)
  --count <char>                  number of pages for node:generate (default 10,
                                  max 200)
  --rsync <char>                  rsync target to store with `hax alias add`
                                  (user@host:/path)
  --project                       with `hax alias add|remove`, use
                                  hax.aliases.yml in this folder instead of
                                  ~/.haxtheweb/aliases.yml
  -V, --version                   output the version number
  --title <char>                  title of the page (node:add / node:edit) or of
                                  the new site
  --content <char>                page content for node:add / node:edit: a URL
                                  (http:// or https://) is fetched, an existing
                                  file path is read, anything else is inline
                                  HTML
  --slug <char>                   Path (slug)
  --published <char>              Publishing status
  --tags <char>                   Tags
  --parent <char>                 Parent
  --order <char>                  Order
  --theme <char>                  Theme
  --hide-in-menu <char>           Hide in menu
  --move <char>                   Move among siblings: up, down, indent or
                                  outdent
  --locked <char>                 Locked (true or false); a locked page can't be
                                  changed until it is unlocked
  -h, --help                      display help for command

Manage files/ (keeps files.json and the upload checks; do not copy files in by hand):
  hax site site:list-files --format json --y --no-i
  hax site site:files-upload --source ./menu.pdf --y --no-i
  hax site site:files-upload --source ./photos --y --no-i
  hax site site:files-upload --source ./menu.pdf --target-path menus --y --no-i
  hax site site:files-delete --file-uuid <uuid> --y --no-i
```

## Common safe examples

```bash
hax site --root . site:items
hax site --root . node:add --title="Page Title" --content="<h1>Page Title</h1><p>Starter content.</p>" --y --no-i --agent
hax site --root . site:search --search "keyword"
hax site --root . site:html
hax site --root . site:md
hax site --root . site:files-upload --source ./menu.pdf --target-path menus --y --no-i --agent
hax site --root . site:list-files --format json --y --no-i
hax site --root . site:rebuild --only images --y --no-i --agent
```
