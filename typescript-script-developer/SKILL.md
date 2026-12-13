---
name: typescript-script-developer
version: 1.1.0
description: |
  Write production-ready TypeScript CLI tools, automation scripts, and batch file
  processors with strict type-checking: TypeScript 5.x with a strict tsconfig, ESM,
  type-safe parseArgs, stderr logging, discriminated-union error types for distinct
  failure modes, exhaustiveness checks via 'never', node:fs/promises, graceful
  SIGINT/SIGTERM handling, and cross-platform support (Linux, macOS, Windows). Run scripts via tsx (default), plain node, Bun, or
  Deno; build for distribution with tsc. Targets Node.js 20 and above plus TypeScript
  5.4+. Use this skill whenever the user asks to create a TypeScript / TS / .ts script,
  typed Node CLI tool, automation, batch processor, or data pipeline, including casual
  phrasings like 'write a typescript script that ...', 'automate this in ts', 'make me a
  typed CLI', or 'I need a one-off TS processor'. Also use when reviewing or hardening an
  existing TypeScript script. Not for a library package, browser code, or a framework
  app (Next.js, Express).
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
    Node.js 20 or newer, TypeScript 5.4+, on Linux / macOS / Windows. Compatible with
    Bun 1.x and Deno 2.x via the `node:` import surface.
---

# TypeScript Script Developer

Production-ready TypeScript scripts: strict tsconfig, ESM, typed argv from `parseArgs`,
an `Error` hierarchy that carries exit codes, exhaustiveness via `never`, and graceful
signals. For a plain JavaScript script, the javascript-script-developer skill applies.

## Skeleton

Every new script has this shape. The entry guard makes the file safe to `import` in a
test; `main()` returns the exit code and only the entry block sets it.

```ts
#!/usr/bin/env node
/**
 * <one-line description>.
 *
 * Usage: tsx script.ts [options] <input>
 * Exit:  0 ok, 1 generic, 2 usage, 3 input, 130 interrupt
 */
import { parseArgs } from "node:util";
import { realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";
import process from "node:process";

interface CliArgs {
  readonly input: string;
  readonly verbose: boolean;
}

abstract class ScriptError extends Error {
  abstract readonly kind: string;
  abstract readonly exitCode: number;
}

class UsageError extends ScriptError {
  readonly kind = "usage" as const;
  readonly exitCode = 2;
}

let verbose = false;
const log = {
  debug: (...a: readonly unknown[]): void => {
    if (verbose) process.stderr.write(`[debug] ${a.join(" ")}\n`);
  },
  error: (...a: readonly unknown[]): void => {
    process.stderr.write(`[error] ${a.join(" ")}\n`);
  },
} as const;

async function main(): Promise<number> {
  const { values, positionals } = parseArgs({
    options: {
      verbose: { type: "boolean", short: "v" },
      help: { type: "boolean", short: "h" },
    },
    allowPositionals: true,
    strict: true,
  });

  if (values.help) {
    /* print help */ return 0;
  }
  if (positionals.length !== 1)
    throw new UsageError("expected exactly one positional argument");

  const args: CliArgs = {
    input: positionals[0]!,
    verbose: values.verbose ?? false,
  };
  verbose = args.verbose;

  process.on("SIGINT", () => process.exit(130));
  if (process.platform !== "win32")
    process.on("SIGTERM", () => process.exit(143));

  // ... real work ...
  return 0;
}

const isEntry =
  process.argv[1] !== undefined &&
  realpathSync(process.argv[1]) === fileURLToPath(import.meta.url);
if (isEntry) {
  main()
    .then((code) => {
      process.exitCode = code;
    })
    .catch((err: unknown) => {
      if (err instanceof ScriptError) {
        log.error(err.message);
        process.exitCode = err.exitCode;
        return;
      }
      log.error("unexpected:", err instanceof Error ? err.stack : err);
      process.exitCode = 1;
    });
}
```

When editing an existing script, match its conventions and tsconfig rather than
imposing this one.

## Workflow

1. If the script needs packages, the repo's lockfile picks the manager; with none, use a
   saved preference or ask once. `references/package-managers.md` has the commands, the
   required dev dependencies, and a starter `package.json`.
2. Default runtime: Node 20+ via `tsx`, built with `tsc` for distribution. Load
   `references/runtimes-and-build.md` for plain `node` type stripping, Bun, Deno, `tsc`
   builds, single binaries, and tsconfig presets.
3. Start the tsconfig from `assets/templates/tsconfig.template.json`: `strict`,
   `noUncheckedIndexedAccess`, `verbatimModuleSyntax`, `NodeNext`.
4. Copy the closest template from `assets/templates/`: `script.template.ts` (single
   purpose), `cli-tool.template.ts` (subcommands), `file-processor.template.ts` (batch
   with a typed bounded pool). `assets/examples/csv-analyzer.ts` is a complete worked
   script (typed CSV streaming, gzip, error hierarchy, running stats).
5. Load `references/patterns.md` for typed argv, discriminated-union errors,
   `assertNever`, branded paths, env validation with zod, async generators, and the
   typed pool.
6. Load `references/cross-platform.md` when the script must run on Windows or macOS too.
7. Load `references/anti-patterns.md` when reviewing or hardening an existing script.
8. Write TSDoc on exported APIs and a `<script>.md` reference from
   `references/documentation.md`.
9. Done when `npx tsc --noEmit` passes and `node scripts/validate-script.mjs <script.ts>`
   scores 90% or more (shebang, TSDoc, `import type`, `node:` prefix, typed `main`,
   declared types, `exitCode` errors, no `any`, parseArgs, stderr logging, no sync fs,
   entry guard, SIGINT). Fix what they flag; after two rounds, report any remaining
   failure with the reason.

## Gotchas

- `tsx`, Bun, and plain `node` strip types without checking them. A script that runs can
  still fail `tsc --noEmit`; CI needs both.
- Plain `node script.ts` (Node 22.18+, 23.6+) only erases syntax. Enums, namespaces, and
  constructor parameter properties (`constructor(readonly path: string)`) throw
  `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX`. Declare fields explicitly and prefer `as const`
  unions; `erasableSyntaxOnly` (TS 5.8+) makes `tsc` enforce it.
- Relative imports under `NodeNext` need an extension: `./helpers.js` when `tsc` or tsx
  builds, the real `./helpers.ts` under plain `node` (with `allowImportingTsExtensions`
  or `rewriteRelativeImportExtensions`). `tsc` does not rewrite `.js` paths for you.
- An arrow typed `(): void => process.stderr.write(...)` fails to compile, because
  `write` returns `boolean`. Use a block body.
- The plain `argv[1] === fileURLToPath(import.meta.url)` guard never matches through an
  npm `bin` symlink, so `main()` silently does nothing. Compare `realpathSync(argv[1])`.
- `process.exit()` can drop stdout still queued for a pipe; set `process.exitCode`.
- `noUncheckedIndexedAccess` is outside `strict` and is the flag that catches
  `arr[0].name` on an empty array. A single `!` right after a length check is fine.
- `catch (err)` is `unknown`; narrow with `instanceof` or a guard. `JSON.parse` returns
  `any`: assign to `unknown`, then validate (zod or a guard) instead of casting.
- `as unknown as T` and `as any` hide real type errors; `@ts-expect-error` (with a
  reason) beats `@ts-ignore` because it fails once the error is gone.
- `__dirname` is undefined in ESM; use `dirname(fileURLToPath(import.meta.url))`.
- Logs go to stderr; stdout is for the script's real output.
- `SIGTERM` is never delivered on Windows; register it on POSIX only.
