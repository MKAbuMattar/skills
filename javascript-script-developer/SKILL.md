---
name: javascript-script-developer
version: 1.1.0
description: |
  Write production-ready Node.js CLI tools, automation scripts, and batch file processors
  in modern JavaScript: ESM by default, argument parsing via the built-in node:util
  parseArgs (no yargs/commander unless complexity demands it), diagnostics on stderr
  (never console.log for logs), node:fs/promises for filesystem work, Error subclasses
  with exit codes, top-level await, graceful SIGINT/SIGTERM handling, and cross-platform
  support (Linux, macOS, Windows). Targets Node.js 20 and above; covers Bun and Deno as
  alternative runtimes. Use this skill whenever the user asks to create a JavaScript /
  Node script, .js or .mjs utility, npm CLI tool, automation, batch processor, or data
  pipeline, including casual phrasings like 'write a node script that ...', 'automate
  this in JS', 'make me a small CLI', 'a quick npx tool', or 'I need a one-off
  processor'. Also use when reviewing or hardening an existing JavaScript script. Not for
  browser code or a framework app (Next.js, Express).
license: MIT
compatibility: claude-code opencode
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
metadata:
  author: MKAbuMattar
  requirements: >-
    Node.js 20 or newer on Linux, macOS, or Windows. Compatible with Bun 1.x and Deno
    2.x via the `node:` import surface.
---

# JavaScript Script Developer

Production-ready Node.js scripts: ESM, `parseArgs`, `node:fs/promises`, diagnostics on
stderr, `Error` subclasses that carry exit codes, and graceful signals. For a TypeScript
script, the typescript-script-developer skill applies instead.

## Skeleton

Every new script has this shape. The entry guard makes the file safe to `import` in a
test; `main()` returns the exit code and only the entry block sets it.

```js
#!/usr/bin/env node
/**
 * <one-line description>.
 *
 * usage: <name> [options] <input>
 * exit:  0 ok, 1 generic, 2 usage, 130 interrupt
 */
import { parseArgs } from "node:util";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import process from "node:process";

let verbose = false;
const log = {
  debug: (...a) => verbose && process.stderr.write(`[debug] ${a.join(" ")}\n`),
  info:  (...a) => process.stderr.write(`[info] ${a.join(" ")}\n`),
  warn:  (...a) => process.stderr.write(`[warn] ${a.join(" ")}\n`),
  error: (...a) => process.stderr.write(`[error] ${a.join(" ")}\n`),
};

class UsageError extends Error {
  constructor(msg) { super(msg); this.exitCode = 2; }
}

async function main() {
  const { values, positionals } = parseArgs({
    options: {
      output:  { type: "string",  short: "o" },
      verbose: { type: "boolean", short: "v" },
      help:    { type: "boolean", short: "h" },
    },
    allowPositionals: true,
    strict: true,
  });
  verbose = values.verbose ?? false;
  if (values.help) { /* print help */ return 0; }

  process.on("SIGINT", () => process.exit(130));
  if (process.platform !== "win32") process.on("SIGTERM", () => process.exit(143));

  // ... real work ...
  return 0;
}

const isEntry =
  process.argv[1] !== undefined &&
  realpathSync(process.argv[1]) === fileURLToPath(import.meta.url);
if (isEntry) {
  main()
    .then((code) => { process.exitCode = code ?? 0; })
    .catch((err) => {
      log.error(err.exitCode != null ? err.message : `unexpected: ${err.stack}`);
      process.exitCode = err.exitCode ?? 1;
    });
}
```

When editing an existing script, match its conventions (CJS stays CJS unless the user
asks to migrate).

## Workflow

1. If the script needs packages, the repo's lockfile picks the manager; with none, use a
   saved preference or ask once. `references/package-managers.md` has the commands,
   `engines`, and when a standalone script needs a `package.json` at all.
2. Node 20+ is the default. Load `references/runtimes.md` when the user mentions Bun or
   Deno, or asks which runtime to use.
3. Copy the closest template from `assets/templates/`: `script.template.js` (single
   purpose), `cli-tool.template.js` (subcommands), `file-processor.template.js` (batch
   with bounded concurrency). `assets/examples/csv-analyzer.js` is a complete worked
   script (streaming CSV, gzip, error classes, running stats).
4. Load `references/patterns.md` for parseArgs details, subcommands, logging, error
   classes, atomic writes, signals with `AbortController`, child processes, streams,
   concurrency pools, progress, and env config.
5. Load `references/cross-platform.md` when the script must run on Windows or macOS too.
6. Load `references/anti-patterns.md` when reviewing or hardening an existing script.
7. Write reference docs from `references/documentation.md`, inline or as `<script>.md`.
8. Done when `node --check <script>` is clean and `node scripts/validate-script.mjs
   <script>` scores 90% or more. It checks shebang, ESM, `node:` prefix, parseArgs,
   stderr logging, sync fs, `require()`, error subclass, main and entry guard, and SIGINT.
   Fix what it flags; after two rounds, report any remaining failure with the reason.

## Gotchas

- A plain `process.argv[1] === fileURLToPath(import.meta.url)` guard fails when the script
  runs through an npm `bin` symlink: `argv[1]` is the link, `import.meta.url` the real
  file, and `main()` silently never runs. Compare against `realpathSync(argv[1])`.
- `process.exit()` ends the process at once and can drop stdout still queued for a pipe.
  Set `process.exitCode` and let the event loop drain.
- `console.log` is for the script's real output only; logs go to stderr so `| jq` and
  `> out.json` stay clean.
- `__dirname` is undefined in ESM. Use `dirname(fileURLToPath(import.meta.url))`;
  `import.meta.dirname` needs Node 20.11+.
- `exec` with user-controlled input is command injection. Use `execFile` with an argument
  array. On Windows, `npm`, `npx`, and other `.cmd` shims do not spawn without a shell;
  use `cross-spawn` or the absolute path.
- `parseArgs` has only `string` and `boolean` types: coerce and validate numbers yourself,
  and keep `strict: true` so unknown flags fail. That failure is a `TypeError` whose
  `code` starts with `ERR_PARSE_ARGS_`; rethrow it as a `UsageError` so it exits 2, not 1
  with a stack trace.
- Sync fs (`readFileSync`, `existsSync`) blocks the event loop; fine for one config read
  at startup, never inside the main flow or a loop.
- `Promise.all` over thousands of items opens them all at once and hits file-descriptor
  and rate limits. Use a bounded pool or `p-limit` past about 50 items.
- `SIGTERM` is never delivered on Windows; register it on POSIX only. SIGINT exits 130,
  SIGTERM 143.
- Use global `fetch` (Node 18+) rather than adding `axios` for a few requests.
- Set `engines.node` in `package.json` when using a feature newer than the Node 20 floor.
