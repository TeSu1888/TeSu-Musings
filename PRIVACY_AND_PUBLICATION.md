# Privacy and Publication Rules

## Default rule

Assume personal and confidential information is private unless the owner explicitly authorizes a specific disclosure. Public repositories should contain only material intended for public release.

## Never commit

Do not commit:
- Email addresses, phone numbers, or physical addresses.
- IP addresses, precise location details, or personal identifiers.
- Passwords, recovery codes, authentication codes, API keys, access tokens, private keys, or session cookies.
- Private correspondence, private conversation exports, or personal records.
- Completed private continuity notes or internal working logs.
- Confidential third-party information.
- Any material whose publication rights or authorization are unclear.

## Before publishing

1. Confirm that the destination repository and branch are correct.
2. Review every file for personal data, secrets, private correspondence, and unrelated content.
3. Check links and embedded metadata for unintended disclosures.
4. Confirm that the content is intended for public release and that the publisher has authority to publish it.
5. Use automated scans as a helpful check, not as proof that a document is safe.
6. Verify the published files after committing.

## If a disclosure is discovered

Do not assume deleting a file from the latest commit removes it from repository history, forks, caches, or copies. Treat exposed credentials as compromised and rotate or revoke them promptly. Assess the scope of any personal-data exposure and take appropriate remediation steps.

## Scope

These rules are practical publication safeguards, not legal advice or a guarantee that all sensitive information can be detected automatically.
