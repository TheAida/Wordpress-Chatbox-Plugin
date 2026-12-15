# Publication status — 15 December 2026

The directory approved the plugin and assigned the registered slug. Version 1.0.4 was published in SVN revision 3869913. The public listing and downloadable ZIP were verified; all 22 runtime file hashes matched the tested package.

The official Aida icon and fully Persian banner were published separately in SVN assets revision 3869983. Both icon sizes and both banner sizes return HTTP 200 from SVN and the WordPress image CDN, with exact hashes matching `.wordpress-org/aida/`. The public directory page was still serving its previous cached artwork at verification time; distinguish uploaded/CDN-ready images from final page cache propagation.

The owner reviewed the Persian text. All 55 official plugin strings and 54 directory strings were submitted to the Stable and Development translation sets, with zero formatting warnings. They are Waiting for a Persian editor's approval. No official Persian language pack is available yet. No email was sent.

The historical review notes below are retained for context; their pending-approval status is superseded by this publication record.

---
# Current review update — 13 December 2026

The reviewer accepted aidasales.ir domain verification but rejected the old Aida Chatbox display name and slug. The replacement is **Aivandis Sales Chatbox for Aida**, requested slug `aivandis-sales-chatbox-for-aida`, version 1.0.4. The plugin header, text domain, main filename, admin title, ZIP root, translation source and GitHub release workflow use the replacement identity. Existing internal settings keys and a legacy REST config route remain compatible.

This supersedes earlier notes below suggesting retention of the old name. The new name is subject to reviewer acceptance; web searches are not trademark clearance. The directory slug change was explicitly requested in the upload form Additional Information. No review email was sent, as requested by the owner; staff assignment of the new slug remains pending.

---

# WordPress.org review follow-up

Review: 17 October 2026, submitted ZIP 1.0.1. Updated ZIP: `dist/aida-chatbox-1.0.2.zip`.

## Ownership verification — domain owner action

Add this record to the existing DNS zone. Keep existing TXT records.

| Field | Value |
| --- | --- |
| Domain | `aidasales.ir` |
| Type | `TXT` |
| Host / name | `@` (zone root, not `www`) |
| Value | `wordpressorg-mohsenadc-verification` |
| TTL | Provider default |

The username in this verification token is required by the review email. It is not part of the plugin title.

After propagation, check with PowerShell:

```powershell
Resolve-DnsName -Name aidasales.ir -Type TXT -Server 1.1.1.1
Resolve-DnsName -Name aidasales.ir -Type TXT -Server 8.8.8.8
```

The expected token must appear in the public answers. On 28 October 2026, the root TXT record was added through the ArvanCloud DNS panel, which confirmed successful creation. Public resolver verification remains pending; the local resolver command was denied by the execution environment.

## Naming and reviewer decision

The plugin title remains **Aida Chatbox**, with slug and text domain `aida-chatbox`. The author remains **Aida Sales**, with `https://aidasales.ir` as the author URL. Promotional official-product wording was replaced with the specific service identity.

Prior Aida chats describe the user as its founder and the product as the AI sales assistant at aidasales.ir. This supports requesting a human ownership/naming review, rather than inserting a personal name or inventing a new brand. It does not establish trademark rights.

DNS verification demonstrates domain control. It does not by itself resolve the review's separate concern about another entity's trademark. Ask the reviewer to reassess the existing name using the verified service identity and clarify what further evidence they require. Do not claim registration, exclusivity, or permission without supporting evidence. No new slug reservation is being requested by this update.

## Completed in version 1.0.2

- Removed explicit text-domain loading and the custom PHP translation loader. WordPress loads translations on demand.
- Removed the generated Persian PHP translation file. Retained the Persian PO contribution source only in the repository, outside the release ZIP.
- Retained translatable UI strings and RTL support. Persian UI text requires a WordPress language pack when available; the ZIP no longer supplies it.
- Added an explicit release allowlist that excludes `.wordpress-org`, `languages`, development files, review notes and prior builds. Directory artwork stays in the repository for separate SVN assets upload.
- Matched the plugin version, runtime version constant and readme stable tag at 1.0.2.

## Submission follow-up — pending

1. Publish and verify the TXT record above.
2. Test activation and settings on a WordPress site, including English, Persian RTL and language-pack behavior. Run Plugin Check against the new ZIP.
3. Upload `dist/aida-chatbox-1.0.2.zip` through the existing submission's Add your plugin page while signed in to the existing account.
4. Reply in the original review email thread with the verified domain and service ownership context, requesting a human reassessment of the naming concern. Do not say verification or upload is complete until it is.

The email's upload, reply and account actions are reviewer requests, not actions performed by this repository update.

## Browser submission attempt — 28 October 2026

The existing WordPress.org submission was opened under the original account. Upload of version 1.0.2 was attempted with service-ownership context and a request to retain the existing name/slug. Automated scanning rejected the upload with `outdated_tested_upto_header`: `Tested up to: 6.7 < 7.1`. The accepted submission still showed version 1.0.1. WordPress Playground was opened for compatibility testing before changing the tested version.
