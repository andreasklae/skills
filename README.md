# Skills

Agent skills I have written, in the [Agent Skills](https://agentskills.io/specification)
format: each one is a folder under `skills/` with a `SKILL.md` (YAML front matter with `name`
and `description`, then the instructions) and whatever files it reads or runs.

| Skill | What it does |
| --- | --- |
| [`apple-design-system`](skills/apple-design-system) | Apple's Human Interface Guidelines as a wiki for designing, building, reviewing and fixing interfaces on Apple platforms, with SF Symbols lookup and a contrast calculator. |
| [`at-ease`](skills/at-ease) | Switch from working to conversation: clear, less technical, reflective replies; looking rather than doing until asked for work again. |
| [`cleanup`](skills/cleanup) | The work is done; leave it tidy. Update the docs, check one relevant brain connection where applicable, run the checks, commit and push, update tickets, clear away scratch, and report briefly. |
| [`obsidian-cli`](skills/obsidian-cli) | Work with Obsidian vaults through the Obsidian CLI: link-aware moves, backlinks, properties, tasks, Bases, Sync, and plugin and theme development. |
| [`postmortem`](skills/postmortem) | Write down what went wrong and why, why this fix, and what in the agent's environment would have caught it sooner. |
| [`surgical`](skills/surgical) | Work like a surgeon on existing code: find the root cause, fix it in place, leave nothing stale, update the docs where they stand. |

`postmortem` knows the brains of Betty, the agent workspace these were written in, and follows
the project's own conventions elsewhere.

## Install

**Claude Code**, one plugin per skill:

```
/plugin install apple-design-system --marketplace andreasklae/skills
/plugin install at-ease --marketplace andreasklae/skills
/plugin install cleanup --marketplace andreasklae/skills
/plugin install obsidian-cli --marketplace andreasklae/skills
/plugin install postmortem --marketplace andreasklae/skills
/plugin install surgical --marketplace andreasklae/skills
```

Or add the marketplace once with `/plugin marketplace add andreasklae/skills` and pick from
`/plugin`.

**Betty:** `betty skills add https://github.com/andreasklae/skills`, or add it from the Skills page.

**By hand:** copy or link a skill's folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (agents that read that folder).

## Credits

`obsidian-cli` started from the skill of the same name in
[kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) (MIT, its notice in
[`skills/obsidian-cli/LICENSE`](skills/obsidian-cli/LICENSE)), and has been extended since.
`apple-design-system` rests on Apple's Human Interface Guidelines, which belong to Apple Inc.; it
links to Apple's pages and copies none of their text (see its
[sources](skills/apple-design-system/sources.md)).

## License

[MIT](LICENSE), except where a skill's folder carries its own notice.
