---
name: obsidian-cli
description: "Interact with Obsidian vaults using the Obsidian CLI: link-aware renames and moves, backlinks, orphans and unresolved links, properties, tags, tasks, templates, Bases, Sync, history, and plugin and theme development (reload, eval, errors, screenshots, DOM). Use when the user asks to restructure or manage their vault, change note metadata, check links or Sync, or develop and debug Obsidian plugins and themes. For plain reading, searching, appending or patching note text, and for anything a widget does, prefer the `obsidian` MCP server when the session has it; this skill says which to use when."
---

# Obsidian CLI

Use the `obsidian` CLI to interact with a running Obsidian instance. Requires Obsidian to be open.

## The CLI or the `obsidian` MCP server

Betty may also give the session the `obsidian` MCP server (tools named `obsidian_*`; check with `list_mcp_servers`). It talks to the same vault through the Local REST API plugin, but it is not a smaller copy of this CLI: each reaches things the other cannot, so pick by the job.

**Use the MCP server for note content** — reading one or several notes, searching (simple or JsonLogic), appending, recent changes, periodic notes, and `obsidian_patch_content`, which inserts text under a heading, block reference or frontmatter field (the CLI can only append or prepend). Its tools work the same in Claude Code and Codex, with no PATH or `vault=` to get right, and they are the **only** way an HTML widget can reach the vault: a widget can call MCP tools (`window.betty.callTool("obsidian", …)`), never a shell command.

**Use the CLI for structure, metadata and the app** — anything the MCP server has no tool for:

- **Renaming or moving a note: always the CLI** (`rename`, `move`). Obsidian rewrites every link that points at it. The MCP server has no rename, and imitating one with read + append + delete leaves every backlink dangling.
- Links and the graph: `backlinks`, `links`, `orphans`, `deadends`, `unresolved`.
- Metadata: `property:read/set/remove`, `tags`, `tasks`, `aliases`, `templates`, `base:query`, `outline`.
- The app: Sync (`sync:status`, history, restore, and the filter via `eval` below), file `history`, plugins and themes, the dev loop, `eval`.

**Deleting**: the CLI's `delete` moves to Obsidian's trash unless given `permanent`. What the MCP server's `obsidian_delete_file` does has not been checked here, so prefer the CLI when a note may need to come back.

Both need Obsidian running. If an MCP call fails while the CLI works, the Local REST API plugin is probably disabled or its key changed: read the server's log with `manage_mcp_server` rather than switching tools silently. Never add or run an Obsidian MCP server by hand; Betty runs it (`setup_mcp_server`).

## Command reference

Run `obsidian help` to see all available commands. This is always up to date. Full docs: https://help.obsidian.md/cli

## Syntax

**Parameters** take a value with `=`. Quote values with spaces:

```bash
obsidian create name="My Note" content="Hello world"
```

**Flags** are boolean switches with no value:

```bash
obsidian create name="My Note" silent overwrite
```

For multiline content use `\n` for newline and `\t` for tab.

## File targeting

Many commands accept `file` or `path` to target a file. Without either, the active file is used.

- `file=<name>` — resolves like a wikilink (name only, no path or extension needed)
- `path=<path>` — exact path from vault root, e.g. `folder/note.md`

## Vault targeting

Commands target the most recently focused vault by default. Use `vault=<name>` as the first parameter to target a specific vault:

```bash
obsidian vault="My Vault" search query="test"
```

## Common patterns

```bash
obsidian read file="My Note"
obsidian create name="New Note" content="# Hello" template="Template" silent
obsidian append file="My Note" content="New line"
obsidian search query="search term" limit=10
obsidian daily:read
obsidian daily:append content="- [ ] New task"
obsidian property:set name="status" value="done" file="My Note"
obsidian tasks daily todo
obsidian tags sort=count counts
obsidian backlinks file="My Note"
```

Use `--copy` on any command to copy output to clipboard. Use `silent` to prevent files from opening. Use `total` on list commands to get a count.

## Plugin development

### Develop/test cycle

After making code changes to a plugin or theme, follow this workflow:

1. **Reload** the plugin to pick up changes:
   ```bash
   obsidian plugin:reload id=my-plugin
   ```
2. **Check for errors** — if errors appear, fix and repeat from step 1:
   ```bash
   obsidian dev:errors
   ```
3. **Verify visually** with a screenshot or DOM inspection:
   ```bash
   obsidian dev:screenshot path=screenshot.png
   obsidian dev:dom selector=".workspace-leaf" text
   ```
4. **Check console output** for warnings or unexpected logs:
   ```bash
   obsidian dev:console level=error
   ```

### Additional developer commands

Run JavaScript in the app context:

```bash
obsidian eval code="app.vault.getFiles().length"
```

Inspect CSS values:

```bash
obsidian dev:css selector=".workspace-leaf" prop=background-color
```

Toggle mobile emulation:

```bash
obsidian dev:mobile on
```

---

## This machine (added 2026-08-09)

Notes specific to this project's setup, learned by using the CLI here.

### The binary is not on PATH

There is no `obsidian` on PATH; the documented `/usr/local/bin/obsidian` symlink is
created only by clicking **Register** in Settings → General, which has not been done.
Use the bundled binary:

```bash
export PATH="/Applications/Obsidian.app/Contents/MacOS:$PATH"
obsidian-cli vaults
```

Note the name is `obsidian-cli`, not `obsidian`. Every example above works if you
substitute it.

### Enabling the CLI without the UI

If commands return *"Command line interface is not enabled"*, the flag lives at the
**top level of `~/Library/Application Support/obsidian/obsidian.json`**, as a sibling
of `vaults`:

```json
{"cli": true, "vaults": {...}}
```

This is not in the official docs. It was traced through the app bundle: the settings
toggle calls `ipcRenderer.sendSync("cli", true)`; the main process handles it with
`ipcMain.on("cli", …)`, which sets `C.cli` and persists via `q()`, defined as
`ne("obsidian", C)` — a write of the config object to `obsidian.json`.

**Obsidian must be quit before writing it**, or the running app overwrites the file on
exit. Restart Obsidian afterwards.

### The vault

This project is one vault rooted at `Thesis/v2`, named `v2`, synced to a remote called
`Master`. A second registration for `Thesis/v2/knowledge-base` is stale — its
`.obsidian` was merged into the parent on 2026-08-09 and the folder removed. Always
pass `vault=v2` explicitly; the CLI otherwise targets the most recently focused vault,
which may be the stale one.

### `eval` is the escape hatch, and it is the only way to reach Sync settings

`obsidian help` lists ~90 commands, but selective sync is not among them. It is
reachable through `eval`:

```bash
obsidian-cli vault=v2 eval code='(() => {
  const s = app.internalPlugins.plugins.sync.instance;
  return JSON.stringify({allowTypes:[...s.filter.allowTypes], ignoreFolders:s.filter.ignoreFolders});
})()'
```

The filter API is `filter.set(allowTypes, allowSpecialFiles, ignoreFolders)` followed by
`instance.requestSaveData()` to persist:

- `allowTypes` — non-markdown types to sync, from `["image","audio","pdf","video"]`.
  Markdown always syncs and is not listed here.
- `ignoreFolders` — vault-relative folder paths, matched as `path === folder` or
  `path.startsWith(folder + "/")`.

To check what a filter change actually does before applying it, use Sync's own
predicate rather than reimplementing the matching:

```bash
obsidian-cli vault=v2 eval code='(() => {
  const f = app.internalPlugins.plugins.sync.instance.filter;
  let n=0, bytes=0;
  for (const file of app.vault.getFiles())
    if (f.allowSyncFile(file.path, false)) { n++; bytes += file.stat.size; }
  return JSON.stringify({files:n, MB:+(bytes/1e6).toFixed(1)});
})()'
```

`sync:status` reports quota (`account usage: X / Y`), and the log is readable via
`instance.syncLog` — but the entries stringify to `[object Object]`, so serialise them
explicitly with `JSON.stringify` to see the `info` and `error` fields.

### `userIgnoreFilters` in `app.json` does *not* affect Sync

Easy to assume otherwise. That setting belongs to the **MetadataCache**: it hides files
from search, graph, and link resolution, and leaves the vault file count and sync set
untouched. Sync exclusion is entirely separate and lives in the Sync plugin's `filter`
(above). Both are useful; do not substitute one for the other.

### What the CLI cannot do

Remote vault management (`/vault/create`, `/vault/delete`, `/vault/rename`) is an
authenticated HTTPS API, not part of the sync socket, and the account token is not
exposed to `eval`. Deleting or recreating a remote vault is a UI-only operation.
Changing the filter also does **not** remove already-uploaded files from the server:
`instance.changeFilter()` only queues newly-*included* files for download.

Run `obsidian help` to see additional developer commands including CDP and debugger controls.
