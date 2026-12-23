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
- Private source material or material whose publication rights or authorization are unclear.

## Continuity and source handling

- Use private, access-controlled storage for completed continuity notes and internal handoffs.
- Record only context relevant to the work and the next useful step.
- Identify primary sources actually consulted; do not imply that unavailable or uninspected records were reviewed.
- Distinguish authoritative current records from older notes, summaries, drafts, and superseded material.
- Preserve material disagreements and uncertainty rather than silently rewriting the record.
- A public source is not automatically licensed for copying or republication. Link to it where appropriate and check reuse rights before incorporating its content.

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
