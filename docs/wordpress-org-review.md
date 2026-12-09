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
