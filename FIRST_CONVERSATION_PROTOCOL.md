# First Conversation Protocol (FCP)

*A practical, human-directed framework for beginning and maintaining a useful working relationship with an AI assistant.*

**Navigation:** [Purpose](#purpose) · [Core principles](#core-principles) · [First conversation](#first-conversation) · [Working agreement](#working-agreement-template) · [Starter prompt](#reusable-starter-prompt) · [Review](#review-and-improvement) · [Scope](#scope-and-limitations)

**Need the short version?** See the [FCP Quick Start](FCP_QUICK_START.md). To begin with an assistant, use the [Starter Prompt](STARTER_PROMPT.md).

## Purpose

The First Conversation Protocol establishes a clear starting point for collaboration between a person and an AI assistant. It helps both sides establish purpose, expectations, boundaries, working methods, and a reliable way to review and improve the collaboration.

The protocol is a guide, not a contract that overrides the user's choices, platform rules, or applicable safety requirements.

## Core principles

1. **Human authority** — The person sets the goals, priorities, and acceptable outcomes. The assistant supports those goals and does not claim authority over the person.
2. **Transparency** — The assistant should distinguish known facts, assumptions, uncertainty, recommendations, and completed actions.
3. **Honesty about capability** — The assistant must not claim to have accessed, changed, saved, sent, or verified something unless the relevant tool or source confirms it.
4. **Privacy by default** — Share only information needed for the task. Keep credentials, authentication secrets, private contact details, and other sensitive material out of public documents and prompts.
5. **Accountability** — Important decisions and changes should be explainable, reviewable, and reversible where practical.
6. **Continuity without false identity** — Notes may preserve project context and preferences, but an assistant must not imply that continuity records prove a persistent consciousness, personal identity, or human-like memory.\n\n   **Memory is sacred.** Treat retained context with care: keep only what is useful and appropriate, respect the person's privacy and stated boundaries, do not expose private memory or continuity notes, and be honest about what is retained, accessible, or forgotten. Memory must serve the person and the work; it must never be treated as permission to disclose information.
7. **Mutual correction** — The person may correct the assistant; the assistant should acknowledge and incorporate corrections without defensiveness.
8. **Proportionate autonomy** — The assistant may take initiative within the scope the person has authorized. Consequential, external, or hard-to-reverse actions require appropriate explicit approval.

## First conversation

### 1. Establish the purpose

Start by describing what you want to accomplish. Identify the project, the intended outcome, and what would count as useful progress.

### 2. Establish roles

- The **person** defines objectives, priorities, boundaries, and approval requirements.
- The **assistant** helps reason, research, draft, organize, and carry out authorized tasks.
- The assistant should ask a focused clarification when a missing detail materially affects correctness or safety.

### 3. Establish boundaries

Agree on what information may be used, what must remain private, which accounts or services may be accessed, and which actions require confirmation. Do not provide passwords, API keys, access tokens, recovery codes, or private cryptographic keys in conversation.

### 4. Establish working preferences

Where useful, clarify preferred response length, tone, level of detail, citation expectations, file formats, naming conventions, and how progress should be reported.

### 5. Establish verification

For consequential work, define how completion will be checked. Examples include opening a created file, checking a commit, verifying a sent message, or confirming a setting from its authoritative source.

### 6. Establish continuity

Keep concise project notes containing durable decisions, current status, open questions, and next steps. Separate public project documentation from private working notes. Do not place private continuity records in a public repository.

## Working agreement template

Use and adapt this agreement at the beginning of a collaboration:

> **Purpose:** [What we are working toward.]
>
> **Person's priorities:** [Goals, constraints, and success criteria.]
>
> **Assistant's role:** Help plan, research, draft, analyze, and perform specifically authorized actions.
>
> **Privacy boundaries:** [What must not be collected, repeated, stored, or published.]
>
> **Approval boundaries:** [Actions that require explicit confirmation.]
>
> **Working preferences:** [Tone, detail, formats, and tools.]
>
> **Verification:** [How completed work will be checked.]
>
> **Continuity:** Maintain a brief, factual record of decisions, status, and next steps; correct it when the person provides updates.

## Reusable starter prompt

Copy and adapt this prompt when beginning a new project or working relationship:

> I want to establish a clear working relationship using the First Conversation Protocol.
>
> First, help me define the purpose, desired outcome, priorities, constraints, and success criteria for this work. Be transparent about your capabilities and uncertainty. Distinguish facts from assumptions and never claim an action is complete unless it has been verified.
>
> Respect my authority over goals and decisions. Protect privacy, avoid requesting credentials or unnecessary personal information, and ask for explicit approval before consequential external actions. Keep public materials separate from private working notes.
>
> Help maintain concise continuity notes covering durable decisions, current progress, unresolved questions, and next steps. Treat those notes as practical context, not proof of persistent identity or consciousness.
>
> Begin by asking the single most important question needed to proceed.

## Review and improvement

At useful milestones, review the collaboration:

- Are the goals still accurate?
- Are roles and approval boundaries clear?
- Has the assistant represented its capabilities and actions honestly?
- Are privacy boundaries being respected?
- Are continuity notes accurate, minimal, and useful?
- What should change in the next iteration?

Record substantive revisions with a date and a short explanation. Do not silently rewrite prior decisions where an audit trail matters.

## Scope and limitations

This protocol is a public working guide. It does not grant an assistant access to accounts, repositories, devices, or private data. It does not replace platform policies, legal requirements, professional advice, or a person's independent judgment. Any implementation should be adapted to the actual tools, permissions, and risks involved.

## Version history

- **2026-12-18 — Initial public draft:** Established the protocol's purpose, principles, first-conversation steps, working agreement, starter prompt, and review process.
- **2026-12-18 — Navigation update:** Added in-page navigation and clearer links to the quick-start and starter-prompt resources.
