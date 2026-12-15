# Aivandis Sales Chatbox for Aida

WordPress connector for the [Aida Sales AI sales assistant](https://aidasales.ir). Embed and configure the website chatbox from the WordPress admin (no manual script-tag edits).

| | |
| --- | --- |
| **Author** | [Aida Sales](https://aidasales.ir) |
| **License** | [GPLv2 or later](https://www.gnu.org/licenses/gpl-2.0.html) |
| **Requires** | WordPress 5.8+, PHP 7.4+ |
| **Stable** | 1.0.4 |

> `readme.txt` in this repo is the [WordPress.org plugin readme](https://developer.wordpress.org/plugins/wordpress-org/how-your-readme-txt-works/) format. This `README.md` is for GitHub.

## Features

- API key from your Aida account
- Position (left / right) and default open or closed state
- Distance from bottom and side (desktop & mobile)
- Auto-open delay and “open once”
- Thinking / processing UI
- Brand colors
- FAQ suggestion questions (up to 3)
- Collect visitor name and phone before chat
- Translation-ready admin with Persian (فارسی) RTL support; translations delivered through WordPress language packs

## Installation

1. Upload the `aivandis-sales-chatbox-for-aida` folder to `/wp-content/plugins/`, or install the ZIP via **Plugins → Add New**.
2. Activate **Aivandis Sales Chatbox for Aida**.
3. Open **Aivandis Sales Chatbox for Aida** in the admin menu.
4. Paste your API key from [app.aidasales.ir](https://app.aidasales.ir) → Channel Settings and save.
5. Remove any old hard-coded Aida `<script>` tag from your theme or page builder.

## About Aida

Aida is a SaaS AI sales assistant (website, Instagram, Telegram, CRM). This plugin is a connector to that service — similar to analytics or live-chat plugins.

- Chatbox script URL is a **fixed** official endpoint (`cdn.aidasales.ir`)
- The plugin does **not** download or execute arbitrary remote code
- Chat replies and leads are handled by Aida’s servers using your API key

**Links:** [Product](https://aidasales.ir) · [Live demos](https://aidasales.ir/i) · [App](https://app.aidasales.ir)

## FAQ

**Do I need an Aida account?**  
Yes. Create one at [aidasales.ir](https://aidasales.ir), get your website chatbox API key, then paste it into this plugin.

**Do I still paste the script tag from the Aida app?**  
No. Enter the API key and options here. The plugin loads the chatbox for you.

**Will settings update with WP Rocket or another cache plugin?**  
Yes. Settings are loaded from WordPress on each page view (not frozen in cached HTML). Saving also purges common page caches.

**Is the chatbox free?**  
The WordPress plugin is free (GPLv2). Aida’s AI service is a separate subscription — see [aidasales.ir](https://aidasales.ir).

## Changelog

### 1.0.4

- Rename the plugin and text domain to Aivandis Sales Chatbox for Aida. Existing option storage and legacy config URLs remain compatible.

### 1.0.3

- Sanitize POST settings, preserve literal backslashes by unslashing once, prefix template variables, and document external cache hooks.

### 1.0.2

- Use WordPress language packs; remove manual and bundled PHP translation loading.
- Package only runtime files, the WordPress readme, and license.
- Clarify the service identity as Aida Sales at aidasales.ir.

### 1.0.1

- Fix: show seconds and “Open once” when auto-open is enabled; same for the visitor-info form text.

### 1.0.0

- Initial release: admin settings, live config loader, cache-friendly updates, English / Persian UI, Aida branding.

## Privacy

When the chatbox is enabled and an API key is set, the visitor browser loads scripts from Aida’s CDN and may send chat messages and optional contact fields to Aida’s servers. See Aida’s terms and privacy policy on [aidasales.ir](https://aidasales.ir).

## Building the WordPress.org ZIP

Run `python tools/build_release.py` from the repository. The script creates `dist/aivandis-sales-chatbox-for-aida-1.0.5.zip` with one `aivandis-sales-chatbox-for-aida/` root and an explicit runtime allowlist. Directory artwork (`.wordpress-org/`), translation source (`languages/`), tests, tools, review notes, Git files and earlier builds stay outside the ZIP. Upload directory artwork separately to the WordPress.org SVN assets directory after approval.

Translations use the `aivandis-sales-chatbox-for-aida` text domain and WordPress language packs. The Persian `.po` file remains in `languages/` as contribution source for translate.wordpress.org; it is not loaded or shipped with the plugin. Until a language pack is published or installed by the site administrator, source strings display in English.

See [the review follow-up notes](docs/wordpress-org-review.md) for DNS ownership verification and remaining reviewer decisions.

## Automatic GitHub releases

Push a new tag matching the plugin header, runtime version and readme stable tag (for example `v1.0.5`) to run `.github/workflows/release.yml`. The workflow builds the install ZIP and publishes it as a GitHub release. WordPress.org submission and SVN deployment remain separate.

## Persian release candidate

Version 1.0.5 is a release candidate. Run `python tools/check_translations.py` before building it. All existing plugin and directory strings have reviewed Persian contribution sources. The public language pack remains dependent on Persian editor approval in translate.wordpress.org; do not advertise the pack as published until the translations API confirms it. Directory artwork is maintained in `.wordpress-org/aida/`.
