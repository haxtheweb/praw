#!/bin/bash

# HAX Ecosystem Onboarding Script
# Takes someone from 0 to contributor; works in any terminal, with optional rules for the Warp terminal
# Version: 1.0
# Author: HAX Team

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Configuration
DEFAULT_BASE_DIR="$HOME/Documents/git/haxtheweb"
GITHUB_ORG="haxtheweb"
# Pinned HAX CLI release installed by setup_hax_cli. The pin lives in .version
# next to this script, which the ecosystem release (ubiquity) rewrites to the
# release it just published, so it moves with every release without a manual
# bump. Override with HAX_CREATE_VERSION=<version> (or "latest").
HAX_ONBOARDING_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd)"
if [ -z "${HAX_CREATE_VERSION:-}" ] && [ -r "$HAX_ONBOARDING_DIR/.version" ]; then
    HAX_CREATE_VERSION="$(tr -d '[:space:]' < "$HAX_ONBOARDING_DIR/.version")"
fi
HAX_CREATE_VERSION="${HAX_CREATE_VERSION:-latest}"

# Repositories this script offers to clone, in the order shown: "name|what it is".
# A plain list (not an associative array) so the script also runs on the
# bash 3.2 that macOS ships.
REPOSITORY_LIST=(
    # Core HAX repositories
    "webcomponents|The heart of HAX: 250+ LitElement-based web components, themes, and DDD design system"
    "create|HAX CLI tool (@haxtheweb/create) for scaffolding components, sites, and managing workflow"
    "haxcms-nodejs|Node.js backend for HAXcms, and the engine inside the desktop app and Make"
    "haxcms-php|PHP backend for HAXcms, offering the same capabilities as the Node.js version"
    "issues|Unified issue tracking repository for the entire HAX ecosystem, plus the onboarding guide"

    # Other ways to run HAX
    "haxcms-browser|HAXcms running entirely in the browser (Make, browser.hax.cloud)"
    "haxcms-desktop|Electron-based desktop application providing a local HAX environment"
    "HAXiam|Multi-user HAXcms where people sign in with their institution's account and get their own space"
    "haxcms-mcp|MCP server that lets AI agents operate a HAXcms instance"

    # Supporting repositories
    "hax11ty|Integration layer bridging HAX components with Eleventy static site generator"
    "json-outline-schema|JSON schema used by HAXcms for content structure and navigation"
    "hax-schema|HAX property schemas defining web component integration with authoring interface"

    # Sites built with HAX
    "haxtheweb.org|The haxtheweb.org site, built as a HAXcms site"
    "learn|Learn HAX tutorials site (learn.hax.cloud), built as a HAXcms site"
    "lab|HAX Lab site (lab.hax.cloud), built as a HAXcms site"
    "art|HAX artwork, posters and brand assets"

    # Additional projects
    "psucdn|CDN and asset management"
    "edtechjoker|IST 256 course materials (web development with web components)"
    "rpg-me|Gamification elements and RPG-style interactions"
)

# What a repository in the list above is, or nothing if it is not listed.
repo_description() {
    local entry
    for entry in "${REPOSITORY_LIST[@]}"; do
        if [[ "${entry%%|*}" == "$1" ]]; then
            echo "${entry#*|}"
            return 0
        fi
    done
    return 0
}

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "\n${PURPLE}================================${NC}"
    echo -e "${PURPLE}$1${NC}"
    echo -e "${PURPLE}================================${NC}\n"
}

# Read a line of user input from the controlling terminal, not stdin.
# When this script is run as `curl ... | bash`, stdin is the script itself, so a
# plain `read` would silently consume script text as answers. Reading from
# /dev/tty keeps every prompt interactive; with no terminal at all we stop
# instead of guessing.
#   prompt_user VAR "Prompt text: " [extra read flags]
prompt_user() {
    local __var="$1" __prompt="$2"
    shift 2
    # `-r /dev/tty` is true whenever the device node exists, so actually try to
    # open it: that fails when the process has no controlling terminal.
    if ! { : < /dev/tty; } 2>/dev/null; then
        print_error "No interactive terminal available to answer: ${__prompt}"
        print_status "Clone the repo and run ./hax-onboarding.sh from a terminal instead of piping it into bash."
        exit 1
    fi
    IFS= read -r "$@" -p "$__prompt" "$__var" < /dev/tty
}

# Function to check prerequisites
check_prerequisites() {
    print_header "Checking Prerequisites"
    
    # any terminal works; in Warp, the optional Warp rules step later applies too
    if [[ -n "${WARP_SESSION:-}" ]]; then
        print_success "Running in Warp Terminal"
    fi
    
    # Check for required tools
    local required_tools=("git" "node" "npm" "curl")
    local missing_tools=()
    
    for tool in "${required_tools[@]}"; do
        if ! command -v "$tool" &> /dev/null; then
            missing_tools+=("$tool")
        fi
    done
    
    if [[ ${#missing_tools[@]} -gt 0 ]]; then
        print_error "Missing required tools: ${missing_tools[*]}"
        print_status "Please install the missing tools and re-run this script"
        exit 1
    fi
    
    print_success "All required tools are installed"
    
    # Check Node.js version
    local node_version=$(node --version | sed 's/v//')
    local required_node="22.0.0"
    
    if [[ $(echo "$node_version $required_node" | tr ' ' '\n' | sort -V | head -n1) != "$required_node" ]]; then
        print_warning "Node.js version $node_version detected. HAX ecosystem needs Node.js 22 or newer (26 is the latest LTS)."
    else
        print_success "Node.js version $node_version is compatible"
    fi
}

# Function to setup directory structure
setup_directories() {
    print_header "Setting Up Directory Structure"
    
    # Get base directory from user
    echo "Where would you like to install the HAX ecosystem?"
    echo "Default: $DEFAULT_BASE_DIR"
    prompt_user BASE_DIR "Enter path (or press Enter for default): "
    
    BASE_DIR=${BASE_DIR:-$DEFAULT_BASE_DIR}
    
    # a leading ~ typed at the prompt is not expanded by the shell
    BASE_DIR="${BASE_DIR/#\~/$HOME}"

    print_status "Creating base directory: $BASE_DIR"
    mkdir -p "$BASE_DIR"
    cd "$BASE_DIR"
    # later steps cd here again from other folders, so keep the full path
    BASE_DIR="$(pwd)"
    
    print_success "Directory structure ready at: $BASE_DIR"
    
    # Export for use in other functions
    export HAX_BASE_DIR="$BASE_DIR"
}

# Function to clone repositories
clone_repositories() {
    print_header "Cloning HAX Ecosystem Repositories"
    
    cd "$HAX_BASE_DIR"
    
    # Check if user has GitHub CLI for better auth
    if command -v gh &> /dev/null; then
        print_success "GitHub CLI detected - using authenticated cloning"
        local clone_cmd="gh repo clone"
    else
        print_status "Using HTTPS cloning (GitHub CLI not detected)"
        local clone_cmd="git clone https://github.com"
    fi
    
    # Ask user which repos they want to clone
    echo "Which repositories would you like to clone?"
    echo "Recommended for beginners: webcomponents, create, haxcms-nodejs, issues"
    echo ""
    echo "Available repositories:"
    
    local counter=1
    local repo_list=()
    
    local entry repo
    for entry in "${REPOSITORY_LIST[@]}"; do
        repo="${entry%%|*}"
        echo "  $counter) $repo - ${entry#*|}"
        repo_list+=("$repo")
        ((counter++))
    done
    
    echo ""
    echo "Enter your selection:"
    echo "  'all' - Clone all repositories"
    echo "  'core' - Clone core repositories (webcomponents, create, haxcms-nodejs, issues)"
    echo "  '1,2,3' - Clone specific repositories by number"
    echo "  'skip' - Skip repository cloning"
    
    prompt_user selection "Selection: "
    
    local repos_to_clone=()
    
    case "$selection" in
        "all")
            repos_to_clone=("${repo_list[@]}")
            ;;
        "core")
            repos_to_clone=("webcomponents" "create" "haxcms-nodejs" "issues")
            ;;
        "skip")
            print_status "Skipping repository cloning"
            return
            ;;
        *)
            # Parse comma-separated numbers
            IFS=',' read -ra NUMBERS <<< "$selection"
            for num in "${NUMBERS[@]}"; do
                num=$(echo "$num" | xargs) # trim whitespace
                if [[ "$num" =~ ^[0-9]+$ ]] && [[ "$num" -ge 1 ]] && [[ "$num" -le ${#repo_list[@]} ]]; then
                    repos_to_clone+=("${repo_list[$((num-1))]}")
                fi
            done
            ;;
    esac
    
    if [[ ${#repos_to_clone[@]} -eq 0 ]]; then
        print_warning "No valid repositories selected"
        return
    fi
    
    # Clone selected repositories
    for repo in "${repos_to_clone[@]}"; do
        print_status "Cloning $repo..."
        
        if [[ -d "$repo" ]]; then
            print_warning "$repo already exists, skipping"
            continue
        fi
        
        if command -v gh &> /dev/null; then
            if gh repo clone "$GITHUB_ORG/$repo" "$repo"; then
                print_success "Successfully cloned $repo"
            else
                print_error "Failed to clone $repo"
            fi
        else
            if git clone "https://github.com/$GITHUB_ORG/$repo.git" "$repo"; then
                print_success "Successfully cloned $repo"
            else
                print_error "Failed to clone $repo"
            fi
        fi
    done
}

# Function to setup HAX CLI
setup_hax_cli() {
    print_header "Setting Up HAX CLI"
    
    print_status "Installing @haxtheweb/create@${HAX_CREATE_VERSION} globally..."
    
    if npm install -g "@haxtheweb/create@${HAX_CREATE_VERSION}"; then
        print_success "HAX CLI installed successfully"
        
        # Test installation
        if command -v hax &> /dev/null; then
            local version=$(hax --version 2>/dev/null || echo "unknown")
            print_success "HAX CLI version: $version"
        else
            print_error "HAX CLI installation failed or not in PATH"
        fi
    else
        print_error "Failed to install HAX CLI"
        print_status "You can install it manually later with: npm install -g @haxtheweb/create@${HAX_CREATE_VERSION}"
    fi
}

# Function to create Warp configuration for HAX development
setup_warp_config() {
    print_header "Configuring Warp for HAX Development"
    
    local warp_config_dir="$HOME/.warp"
    local rules_dir="$warp_config_dir/rules"
    local rules_file="$rules_dir/hax-development.md"

    # Writing into ~/.warp changes what every Warp agent session loads as context,
    # so ask first (and never silently overwrite an existing rules file).
    echo "This step writes HAX development rules to: $rules_file"
    if [[ -f "$rules_file" ]]; then
        print_warning "$rules_file already exists and would be overwritten"
    fi
    local write_rules
    prompt_user write_rules "Write Warp rules file? (y/N): "
    if [[ ! "$write_rules" =~ ^[Yy]$ ]]; then
        print_status "Skipping Warp rules file"
    else
    mkdir -p "$rules_dir"

    # Create HAX-specific Warp rules
    cat > "$rules_file" << 'EOF'
# HAX Ecosystem Development Rules

## Environment Setup
- Start new terminals in the folder where your HAX repositories are cloned
- Use local HAX CLI commands instead of npx (run `hax` not `npx @haxtheweb/create`)
- When running HAX commands, use `--y`, `--no-i`, and `--auto` flags to prevent interactive interruptions

## HAX CLI Commands
- Create web components: `hax webcomponent my-element --y`
- Create HAX sites: `hax site mysite --y`
- Start development server: `hax serve`
- Run DDD compliance audit: `hax audit`
- Update HAX CLI: `hax update`

## Web Component Development
- Use pure JavaScript with LitElement (NO TypeScript compilation)
- Use single quotes and avoid semicolons where possible
- Use `globalThis` instead of `window` for global references
- Import from pre-compiled JavaScript distributions for third-party libraries
- Modern syntax such as optional chaining (`?.`) and nullish coalescing (`??`) is fine now that the Polymer build is gone

## Design System
- Use DDD design system located at `elements/d-d-d` for consistency
- Leverage DDD for fonts, colors, padding, spacing, margins
- SimpleColors system is legacy - use DDD when possible

## Content Structure
- HAXcms sites use `site.json` for page structure (JSON outline schema)
- Content files go in `pages/` directory
- Assets go in `files/` directory
- Metadata should include OER Schema parameters for educational content

## Build Process
- Run `yarn run build` after changes to HAXCMSLitElement themes
- Don't manually edit `custom-elements.json` - it's auto-generated
- Traditional build commands are not used in this monorepo

## Accessibility
- Always audit for accessibility enhancements when working on components
- Ensure proper ARIA labels, alt text, and semantic markup
- Test with screen readers and keyboard navigation

## Issues and Development
- Check the unified issue queue at https://github.com/haxtheweb/issues for any repository work
- Follow HAX community pillars: Accessible, Extensible, Free/Open, Efficient, Platform Agnostic, Remixable, Sustainable
EOF

    print_success "Created HAX development rules for Warp"
    fi

    # Create project-specific WARP.md files, but only inside checkouts whose
    # origin is a haxtheweb repository. Anything else under the base directory
    # (unrelated projects, forks of other orgs) is left untouched.
    cd "$HAX_BASE_DIR"

    local origin_url
    for dir in */; do
        if [[ -d "$dir" && -d "$dir/.git" ]]; then
            local repo_name=$(basename "$dir")
            origin_url="$(git -C "$dir" remote get-url origin 2>/dev/null || true)"
            if [[ ! "$origin_url" =~ ^(https://|ssh://git@|git@)github\.com[/:]haxtheweb/ ]]; then
                print_status "Skipping $repo_name (origin is not a github.com/haxtheweb repository)"
                continue
            fi

            if [[ ! -f "$dir/WARP.md" ]]; then
                print_status "Creating WARP.md for $repo_name"
                
                cat > "$dir/WARP.md" << EOF
# HAX $repo_name Development

This repository is part of the HAX ecosystem. Follow HAX development guidelines:

## Quick Start
- Use \`hax\` CLI commands for scaffolding and development
- Follow unbundled JavaScript approach (no TypeScript compilation)
- Use DDD design system for consistency
- Ensure accessibility compliance

## Common Commands
- Start development: \`hax serve\`
- Build project: \`yarn run build\`
- Audit DDD compliance: \`hax audit\`

## Repository Purpose
$(d="$(repo_description "$repo_name")"; echo "${d:-Part of the HAX ecosystem}")

## Getting Help
- Check issues at: https://github.com/haxtheweb/issues
- Documentation: https://learn.hax.cloud
- HAX CLI help: \`hax --help\`
EOF
            fi
        fi
    done
    
    print_success "Project WARP.md files created"
}

# Function to setup development environment
setup_dev_environment() {
    print_header "Setting Up Development Environment"
    
    cd "$HAX_BASE_DIR"
    
    # Setup webcomponents repo if it exists
    if [[ -d "webcomponents" ]]; then
        print_status "Setting up webcomponents repository..."
        cd webcomponents
        
        if [[ -f "package.json" ]]; then
            # webcomponents installs with yarn (it tracks yarn.lock), and only on
            # the Node.js line its package.json engines names (the latest LTS)
            if ! command -v yarn &> /dev/null; then
                print_status "Installing yarn..."
                npm install -g yarn || print_warning "Could not install yarn (try: npm install -g yarn)"
            fi
            print_status "Installing dependencies..."
            if command -v yarn &> /dev/null && yarn install; then
                print_success "Dependencies installed for webcomponents"
            else
                print_warning "Failed to install dependencies for webcomponents. It needs yarn and the Node.js version in its package.json engines (the latest LTS); see the error above."
            fi
        fi
        
        cd "$HAX_BASE_DIR"
    fi
    
    # Setup create repo if it exists
    if [[ -d "create" ]]; then
        print_status "Setting up create repository..."
        cd create
        
        if [[ -f "package.json" ]]; then
            print_status "Installing dependencies..."
            if npm install; then
                print_success "Dependencies installed for create"
                
                # Point the hax command at this checkout. It runs dist/create.js,
                # which only exists after a build, so build first: linking
                # without it would replace the installed CLI with a broken one.
                print_status "Building and linking for local development..."
                if npm run build && npm link; then
                    print_success "hax now runs your create checkout (run npm run build after changes)"
                else
                    print_warning "Could not build and link create; hax still runs the installed release"
                fi
            else
                print_warning "Failed to install dependencies for create"
            fi
        fi
        
        cd "$HAX_BASE_DIR"
    fi
}

# Function to create helpful aliases and shortcuts
create_shortcuts() {
    print_header "Creating Development Shortcuts"
    
    local shell_config=""
    
    # Detect shell and config file
    if [[ "$SHELL" == *"zsh"* ]]; then
        shell_config="$HOME/.zshrc"
    elif [[ "$SHELL" == *"bash"* ]]; then
        shell_config="$HOME/.bashrc"
    else
        print_warning "Unknown shell, skipping alias creation"
        return
    fi
    
    local marker="# HAX Development Aliases (added by hax-onboarding.sh)"
    if grep -qF "$marker" "$shell_config" 2>/dev/null; then
        print_warning "HAX aliases already present in $shell_config, not adding them again"
        print_status "Edit the block under '$marker' by hand if the base directory changed"
        return
    fi

    print_status "Adding HAX aliases to $shell_config"

    # Shell-quote the base directory once (printf %q) and export it; the aliases
    # reference the variable instead of interpolating the raw path, so spaces,
    # quotes or metacharacters in the chosen path cannot break out of them.
    local qdir
    qdir="$(printf '%q' "$HAX_BASE_DIR")"

    # Create HAX aliases section
    cat >> "$shell_config" << EOF

$marker
export HAX_BASE_DIR=$qdir
alias haxdir='cd "\$HAX_BASE_DIR"'
alias haxwc='cd "\$HAX_BASE_DIR/webcomponents"'
alias haxcreate='cd "\$HAX_BASE_DIR/create"'
alias haxdocs='cd "\$HAX_BASE_DIR/docs"'
alias haxissues='cd "\$HAX_BASE_DIR/issues"'
alias haxserve='hax serve --y --no-i --auto'
alias haxaudit='hax audit'
alias haxbuild='yarn run build'

# HAX environment variable
export HAX_DEV_PATH="\$HAX_BASE_DIR"

EOF

    print_success "HAX development aliases added to $shell_config"
    print_status "Run 'source $shell_config' or restart your terminal to use aliases"
}

# Function to generate onboarding summary
generate_summary() {
    print_header "Onboarding Summary"
    
    cat << EOF
🎉 HAX Ecosystem Onboarding Complete!

## What's Been Set Up:
✅ HAX ecosystem repositories cloned to: $HAX_BASE_DIR
✅ HAX CLI (@haxtheweb/create) installed globally
✅ Agent rules offered (WARP.md files, plus optional Warp terminal rules)
✅ Project WARP.md files created for each repository
✅ Development shortcuts and aliases configured

## Quick Start Commands:
- Navigate to HAX directory: haxdir
- Start development server: hax serve
- Create new web component: hax webcomponent my-element --y
- Create new site: hax site mysite --y
- Audit DDD compliance: hax audit

## Development Workflow:
1. Ask your AI agent (Claude Code, Warp, Codex or another) about the codebase
2. Create components with: hax webcomponent [name] --y
3. Test components with: hax serve
4. Build changes with: yarn run build (when needed)
5. Check issues at: $HAX_BASE_DIR/issues

## Working with an AI agent:
- Rules: PRAW's RULES.md and WARP.md files carry HAX's conventions (Warp loads WARP.md on its own)
- Skills: run `hax skills install --all` so any agent can use HAX's skills
- Prompts: see AGENT_PROMPTS.md in your HAX folder

## Next Steps:
1. Restart your terminal or run: source ~/.zshrc (or ~/.bashrc)
2. Try: haxdir && hax --help
3. Explore the webcomponents directory: haxwc
4. Check out the docs: haxdocs
5. Create your first component!

## Getting Help:
- HAX CLI help: hax --help
- Documentation: $HAX_BASE_DIR/docs
- Issues: $HAX_BASE_DIR/issues
- Ask your agent: "How do I create a HAX web component?"

Happy coding with HAX! 🚀
EOF
}

# Function to create initial agent prompts
create_agent_prompts() {
    print_header "Creating Helpful Agent Prompts"
    
    cat > "$HAX_BASE_DIR/AGENT_PROMPTS.md" << 'EOF'
# Helpful AI Agent Prompts for HAX Development

## Getting Started
- "Show me how to create a new HAX web component"
- "What are the key files I should know about in the HAX ecosystem?"
- "Explain the HAX development workflow"
- "How do I use the DDD design system in my components?"

## Component Development
- "Create a new LitElement web component following HAX standards"
- "Add HAX schema properties to make my component HAX-capable"
- "Implement accessibility features in my web component"
- "Convert this component to use DDD design tokens"

## Site Development
- "Create a new HAXcms site with custom theme"
- "Add educational content with proper OER schema metadata"
- "Implement responsive design using DDD system"
- "Create interactive learning components"

## Debugging & Troubleshooting
- "Help me debug this HAX component that's not rendering properly"
- "Why isn't my component appearing in the HAX editor?"
- "Fix accessibility issues in my component"
- "Resolve build errors in the webcomponents monorepo"

## Code Review & Quality
- "Review this component for HAX best practices"
- "Audit this code for accessibility compliance"
- "Optimize this component for performance"
- "Ensure this follows HAX coding standards"

## Documentation & Learning
- "Explain how HAX schema works"
- "What are the HAX community pillars and how do they apply to development?"
- "Show me examples of well-structured educational components"
- "How does the HAX ecosystem relate to web standards?"

## Advanced Tasks
- "Create a custom HAX theme following the architecture patterns"
- "Implement a complex educational interaction component"
- "Add analytics integration following HAX patterns"
- "Create a component library following HAX standards"

## Tips for Better Prompts
1. Be specific about what you're trying to accomplish
2. Mention if you're working on educational content
3. Reference HAX standards and best practices
4. Include context about accessibility requirements
5. Mention which repository you're working in

## Example Detailed Prompt
Instead of: "Make a button component"
Try: "Create a HAX-capable button web component using LitElement that follows DDD design system standards, includes proper accessibility attributes, and can be used in educational content. The button should support different variants and be configurable through the HAX editor."
EOF

    print_success "Created helpful agent prompts guide at: $HAX_BASE_DIR/AGENT_PROMPTS.md"
}

# Main execution function
main() {
    clear
    
    cat << 'EOF'
    __  __  ___   _  __   ____        __                          ___              
   / / / / /   | | |/ /  / __ \____  / /_  ____  ____ __________/ (_)___  ____ _  
  / /_/ / / /| | |   /  / / / / __ \/ __ \/ __ \/ __ `/ ___/ __  / / __ \/ __ `/  
 / __  / / ___ |/   |  / /_/ / / / / /_/ / /_/ / /_/ / /  / /_/ / / / / / /_/ /   
/_/ /_/ /_/  |_/_/|_|  \____/_/ /_/_.___/\____/\__,_/_/   \__,_/_/_/ /_/\__, /    
                                                                      /____/     

Welcome to the HAX Ecosystem Onboarding Script!

This script will set up everything you need to start contributing to HAX,
with whichever AI agent you work in.

EOF
    
    prompt_user REPLY "Press Enter to continue..."
    
    # Run setup steps
    check_prerequisites
    setup_directories
    clone_repositories
    setup_hax_cli
    setup_dev_environment
    setup_warp_config
    create_shortcuts
    create_agent_prompts
    
    # Final summary
    generate_summary
    
    print_success "\n🎉 Onboarding complete! Welcome to the HAX ecosystem!"
}

# Run main function if script is executed directly
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    main "$@"
fi