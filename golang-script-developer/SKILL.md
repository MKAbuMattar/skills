---
name: golang-script-developer
version: 1.1.0
description: |
  Write production-ready Go CLI tools, automation programs, and batch file processors with
  idiomatic Go patterns: Go modules layout, the standard library flag package by default
  (or cobra/urfave-cli for complex CLIs), structured logging via log/slog, error wrapping
  with fmt.Errorf %w plus errors.Is/errors.As, context.Context for cancellation,
  signal.NotifyContext for graceful SIGINT/SIGTERM, distinct exit codes per failure mode,
  //go:embed assets, race-free concurrency with errgroup, and cross-compile support
  (GOOS/GOARCH) for Linux, macOS, Windows. Targets Go 1.22 and above. Use this skill whenever the user asks
  to create a Go / Golang script, .go program, single-binary CLI tool, automation, batch
  processor, or data pipeline, including casual phrasings like 'write a go program that
  ...', 'automate this in golang', 'make me a go CLI', or 'I need a single-binary tool'.
  Also use when reviewing or hardening an existing Go program. Not for a web server, an
  HTTP API, or a database-backed service.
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
    Go 1.22 or newer on Linux, macOS, or Windows. Cross-compiles to any GOOS/GOARCH the
    toolchain supports.
---

# Go Script Developer

Production-ready Go CLIs: `flag` (or cobra), `log/slog`, `%w` error chains, context
cancellation via `signal.NotifyContext`, typed exit errors, `errgroup` concurrency, and
cross-compiled single binaries.

## Skeleton

Every new program has this shape. `main` only parses, wires signals, and maps errors to
exit codes; `run(ctx, args)` does the work and returns an error, so it is testable and
every `defer` in it runs.

```go
// Package main implements <one-line description>.
//
// Usage: my-tool [options] <input>
// Exit:  0 ok, 1 generic, 2 usage, 3 input, 130 interrupt
package main

import (
	"context"
	"errors"
	"flag"
	"fmt"
	"log/slog"
	"os"
	"os/signal"
	"syscall"
)

const (
	exitOK = 0; exitGeneric = 1; exitUsage = 2; exitInput = 3
	exitInterrupt = 130
)

type exitError struct{ code int; err error }
func (e *exitError) Error() string { return e.err.Error() }
func (e *exitError) Unwrap() error { return e.err }

type args struct {
	input   string
	verbose bool
}

func parseArgs() (args, error) {
	fs := flag.NewFlagSet("my-tool", flag.ContinueOnError)
	fs.SetOutput(os.Stderr)
	var a args
	fs.BoolVar(&a.verbose, "v", false, "enable debug logging")
	if err := fs.Parse(os.Args[1:]); err != nil { return a, err }
	if fs.NArg() != 1 {
		return a, &exitError{code: exitUsage, err: fmt.Errorf("expected one positional argument")}
	}
	a.input = fs.Arg(0)
	return a, nil
}

func run(ctx context.Context, a args) error {
	slog.Info("processing", "input", a.input)
	// ... real work, respecting ctx
	return nil
}

func main() {
	a, err := parseArgs()
	if err != nil {
		if errors.Is(err, flag.ErrHelp) { os.Exit(exitOK) }
		var ee *exitError
		if errors.As(err, &ee) { fmt.Fprintln(os.Stderr, "error:", err); os.Exit(ee.code) }
		fmt.Fprintln(os.Stderr, "error:", err); os.Exit(exitUsage)
	}

	level := slog.LevelInfo
	if a.verbose { level = slog.LevelDebug }
	slog.SetDefault(slog.New(slog.NewTextHandler(os.Stderr, &slog.HandlerOptions{Level: level})))

	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()

	if err := run(ctx, a); err != nil {
		var ee *exitError
		if errors.As(err, &ee) { slog.Error(ee.Error()); os.Exit(ee.code) }
		if errors.Is(err, context.Canceled) { slog.Info("interrupted"); os.Exit(exitInterrupt) }
		slog.Error("unexpected", "err", err); os.Exit(exitGeneric)
	}
}
```

When editing an existing program, keep its CLI library, logger, and layout.

## Workflow

1. Set the Go floor in `go.mod` (default 1.22; 1.23 for range-over-func iterators),
   starting from `assets/templates/go.mod.template`.
2. Copy the closest template from `assets/templates/`: `main.template.go` (single file),
   `cli-tool.template.go` (hand-dispatched subcommands, no dependency),
   `file-processor.template.go` (`errgroup` with bounded concurrency).
   `assets/examples/csv-analyzer/main.go` is a complete worked program (streaming CSV,
   gzip, typed errors, running stats, JSON or text output).
3. Load `references/patterns.md` for module layout, flag parsing, subcommands, slog,
   sentinel and typed errors, exit codes, context, errgroup, `//go:embed`, atomic writes,
   and env config.
4. Load `references/cross-platform.md` for build constraints, `runtime.GOOS`, user dirs,
   and Windows signal behavior; `references/build-and-distribution.md` for the
   cross-compile matrix, goreleaser, version stamping, containers, and static binaries.
5. Load `references/anti-patterns.md` when reviewing or hardening an existing program.
6. Write GoDoc on exports and a man-page-style `README.md` from
   `references/documentation.md`.
7. Done when `go vet ./...` and `go build ./...` are clean and
   `bash scripts/validate-script.sh <main.go>` scores 90% or more (package doc, slog,
   `%w`, `errors.Is`/`As`, `NotifyContext`, ctx parameters, exit codes, `filepath`, no
   `ioutil`, no `panic`, flag parsing, `main`/`run` split, stderr logging, no cgo). Add
   `go test -race ./...` when there is concurrency. Fix what they flag; after two rounds,
   report any remaining failure with the reason.

## Gotchas

- `fmt.Errorf("...: %v", err)` breaks the chain; `errors.Is(err, context.Canceled)` in
  `main` then misses an interrupt and exits 1 instead of 130. Wrap with `%w` at every
  layer.
- `os.Exit` skips deferred calls. Call it only in `main`, after `run` has returned.
- `defer f.Close()` on a file you wrote discards the close error, which can be the only
  sign the data never reached disk. Check `Close` (and `Sync` for atomic writes).
- After the first Ctrl-C, `NotifyContext` keeps capturing the signal, so a second Ctrl-C
  does nothing. Call `stop()` once `ctx` is done if a stuck shutdown should be killable.
- `flag` stops at the first positional argument: `my-tool input.csv -v` treats `-v` as a
  second positional. Document flags-first, or use cobra if users expect otherwise.
- The `go` line in `go.mod` is a minimum; since Go 1.21 an older toolchain downloads the
  newer one (`GOTOOLCHAIN=auto`), which fails in offline CI. It also sets language
  semantics: per-iteration loop variables need `go 1.22` or later there.
- `path.Join` always uses `/`; use `path/filepath` for disk paths. `//go:embed` patterns
  are the reverse: slash-separated and relative to the source file.
- Pass `ctx` as the first parameter; never store it on a struct. `defer cancel()` after
  every `WithCancel` / `WithTimeout`.
- Every goroutine needs a way out through `ctx.Done()`. Use `errgroup.WithContext` plus
  `SetLimit(n)` over a raw `WaitGroup` so the first error cancels the rest.
- `CGO_ENABLED=0` for static, cross-compilable binaries; a cgo dependency (for example
  `mattn/go-sqlite3`) needs a C cross-toolchain. Prefer pure-Go alternatives.
- `ioutil` is deprecated; use `os.ReadFile`, `os.WriteFile`, `io.ReadAll`.
