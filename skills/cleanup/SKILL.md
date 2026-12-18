---
name: cleanup
description: "The work is done; leave it tidy. Work out what clean means in this repo, then update and correct its docs in its own form, run its checks, commit and push this session's work, update tickets, clear away scratch, and report briefly: what was done, what would make future work easier, and what's outstanding."
---

# Cleanup

The work is done. Leave the place the way a good guest leaves a kitchen: your own
mess gone, everything where it belongs, nothing added that the house doesn't use.

**First work out what clean means here.** Every repo answers differently, so look
before you tidy: its CLAUDE.md or AGENTS.md, README, contributing guide, its docs or
brain and how they are kept, its hooks, CI and scripts, its branches and how work
lands, its tickets. Then do what it asks, in its form. What follows are things to
look out for, not a recipe. A repo with a plain README gets its README updated, not
a wiki seeded; a repo without postmortems doesn't get one.

**Clean up after yourself.** This session's work and its leftovers: scratch files,
debug logging, servers and watchers you started, worktrees, throwaway branches, test
data. For each, ask: was this only scaffolding for my work, or is it worth keeping?
A test that guards the change stays, and is left where and how the repo keeps its
tests. No bloat, but nothing valuable thrown out. Leave everything else as you found
it. An obvious small fix is fine, like the cup that plainly goes in the dishwasher.
Changes you didn't make stay out of your commits (another session may be working
here) and go in the report. In doubt, ask.

**Docs.** Update what describes the changed thing, where it stands, and read it for
what is now wrong, or was wrong already: correct it, don't append beside it. Write
the why, not only the what: why it is this way, why this and not the alternative,
what it protects against. Sweep for the old names, paths and values and read every
hit. Where the repo keeps a wiki or brain, strengthen it: a page if the work earned
one, links both ways, its index, its lint or check.

**One connection while the work is fresh.** If this project keeps a brain, use a
page you worked with to check one possible missing link. In Betty, from the
project root, try `betty memory nominations . --page "relative/path.md"`
when available. Older versions may return the whole project's shortlist.
Consider only a pair touching that page and relevant to this work. Read both
ends before judging. If no pair fits, stop here and continue with the checks.

If one page would help a future reader of the other, add a contextual link
where they would need it and verify the destination. Follow the brain's rules.
In Betty, after verifying a nominated link, record it with
`betty memory linked "<exact pair id>" "why"`. Use `betty memory dismiss`
with the exact id and a reason only for clear coincidences. Leave uncertain
pairs open. A shared session alone proves little. Keep this to one pair and
skip it when the task is read-only or the brain is out of scope.

**Find the checks, then run them.** Look on purpose for every check the repo has
(pre-commit hook, CI workflow, tests, lint, typecheck, format, its own scripts) so
none is missed. Never skip a hook. A failure in your work, fix; one elsewhere, report.

**Commit and push.** Logical commits in the repo's message style. Usually to the
current branch, but think about where work lands: a protected main, or a
main/staging/development flow, may mean branching first. Ask when it isn't clear. No
PR or merge unless told to.

**Tickets.** If the work came from a ticket or issue, set its status the way the repo
does (done if it landed, in review if it waits on a branch or PR) and comment with
what was done.

**Postmortem.** If the work took real debugging or changed a default or rule, and the
repo keeps postmortems, write one the way the postmortem skill does. If it keeps
none, or it's borderline, ask.

**Whatever else finishing demands.** A changelog, a migration, a version, a generated
file: if this work isn't finished without it, do it.

**In proportion.** A one-line fix gets a one-line doc touch. The cleanup should be
smaller than the work it follows.

Then report in plain words, short enough to read in a minute. Leave nothing out, but
give no detail unless asked:

1. **Done**: what the work did.
2. **Tidied**: docs, commits (and where they were pushed), tickets, postmortem. Say
   plainly what was not verified.
3. **Looking back**: what slowed the work down, and what change would make any future
   work here easier (a missing check, a doc pointer, a tool, access to something).
   General, not fitted to this one task. Do what the repo's docs ask you to do
   unprompted; offer the rest.
4. **Outstanding**: unfinished work, problems noticed outside the task, changes left
   uncommitted that weren't yours, anything waiting on the user.

$ARGUMENTS
