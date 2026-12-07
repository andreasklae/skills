---
name: postmortem
description: "Write down what went wrong and why: a postmortem of a debugging session, incident or fix, together with what in the agent's environment (instructions, checks, tools, access) would have caught it sooner. Use when the user types /postmortem, asks for a postmortem, retro, retrospective or write-up of a bug, outage or fix, asks why something took so long to find, or accepts the offer to document a problem that took real debugging."
---

# Postmortem

A postmortem records why something went wrong, why this fix and not another, and what would
have caught it sooner. How to write one is already written down; this skill does not repeat
it, so that there is one place to change it. What this skill adds is step 3: turning "why it
was not caught" into concrete changes to the agent's environment.

## 1. Find where it goes, and read how it is written

- **Betty, or any page of Master's brain** (the folder the global contract names): the
  procedure is `OPERATIONS.md` § Postmortem, the page's shape and rules are
  `wiki/postmortems/index.md`. Read both now. Writing from recall is the failure
  `OPERATIONS.md` opens with: a step the manual states plainly, silently dropped.
- **A project with its own brain or docs:** follow how it documents things — its brain's
  `CLAUDE.md`, a postmortems, incidents or ADR folder, its wiki. Look before asking.
- **No convention:** ask the user where it should live. Offer the sections in Master's
  `wiki/postmortems/index.md` as the shape; nothing in them is specific to Betty.

## 2. Read the record

The session is the source, not your memory of it. In the current session, `betty context
recall <session> <step>` gives back a step that was cleaned up. An earlier session is found
with `betty memory search "<what happened>"`. Keep what was **run**, what was **read** and
what you **infer** apart; a reason you supplied yourself is not a reason.

Find out whether a ticket reported it: a `[[ticket:n]]` in the session, an issue it names, or
`gh issue list --search "<words>"` on the repository. If one did, the postmortem cites it
(`tickets:` in its frontmatter, and a link to the issue where it says what was reported),
and the ticket gets a comment linking the postmortem. That is how the project documents
links to tickets (Master's `SCHEMA.md`, § Frontmatter and § Linking), when it has tickets.

## 3. Why it was not caught: look at the environment

The third cause, why nothing caught it, is usually the most valuable. Walk these lenses
over the record (adapted from mattpocock's `/retro`). Each finding names what the agent
lacked, where in the session it cost, and the smallest change that would have prevented it.

- **Navigation.** A file or fact took long to find; two files depended on each other with
  nothing saying so. The fix is a link in the page the agent was already reading, not a line
  in a file every session pays for.
- **Automated checks.** A mistake a check could have caught. Read the repository's own
  checks first (its pre-commit hook, CI, test and lint commands; in Betty
  `scripts/check-scripts.sh`): a check that exists but is unwired or silently broken is the
  finding, not a new one. A repository with no guardrail at all is itself a finding. A
  mechanical violation (a fixed pattern, a banned call, a file in the wrong place) gets a
  deterministic check, not a prose rule.
- **Steering files.** An instruction that was missing, wrong or ignored, or one that changes
  nothing and should go. Prefer moving a rule into a check, or into a page read on demand,
  over adding to anything loaded every session.
- **Tool economy.** Expensive calls: a whole file read for one fact, output read that only
  needed counting, several calls one script would have made (the contract's principle 4).
- **Information access.** Something crucial the agent could not see: a log, a service's
  state, the running app. Name the access that would have shown it.

Rank the findings by cost: what wasted most, or will recur most. Leave out a lens that found
nothing; if none found anything, say so.

## 4. Present, then write

Show the user the ranked findings before applying any of them: they change files other
sessions depend on. Then write the postmortem by the procedure from step 1. The findings
go into its existing sections: applied ones under what was changed, declined ones with
their reason under the rejected alternatives, deferred ones under what remains. In a Betty
brain, a failure that keeps recurring also gets a count in `FRICTION.md`.
