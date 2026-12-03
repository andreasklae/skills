---
name: surgical
description: "Work like a surgeon on existing code: find the root cause, fix it in place, leave nothing stale, update the docs where they stand, report what's out of scope, and write a postmortem when it earns one."
---

# Surgical

Fix it the way a surgeon would: go to exactly where the fault is, fix it there, and
leave nothing behind. AI fixes tend to become patchwork, with a wrapper here, a
fallback there and a stale file nobody touched. Don't add to that.

**Diagnose before you cut.** Find the root cause and fix it there, not downstream
where it shows. Fix the cause, not the example. If you can't explain why the bug
happens, you aren't ready; if something is unclear, say so and ask. Reproduce it
first, and show the fix makes it go away.

**Replace, don't layer.** Change the code in place. No wrappers around broken code,
fallback branches, compat shims, `_v2` copies or flags that switch between old and
new. Match the surrounding style. Nothing speculative: no handling for cases that
can't happen, no options nobody asked for.

**Leave nothing stale.** Whatever your change makes wrong gets fixed: dead code,
files and imports go; files, tests, config and comments that still describe the old
way get updated. Then grep for the old names, paths and values, and read every hit.

**Minimal on the other side.** Judge by the end state, not the diff. The best fix
often deletes more than it adds. Every changed line should trace to the task.

**Report what's out of scope.** Unrelated problems you notice are not ignored and not
fixed (unless the current work needs them). Report them.

**Docs are part of the operation.** Update the doc that describes what changed,
in place, and note the change briefly there. Don't add a new md file beside it.

**Postmortem when it earns one.** If the fault was subtle, recurring, costly or
taught something worth knowing, write one where the project keeps them (in a brain:
`postmortems/`, linked from its index).

**Understood, not obeyed.** Each rule protects against a mess. When one's reason
doesn't reach the case (a public API that needs compatibility, a doc that truly
needs its own page), break it and say why.

Close with a short account: the cause, what changed, what was updated or removed,
and anything out of scope you found.

$ARGUMENTS
