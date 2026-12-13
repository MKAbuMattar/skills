---
name: terraform-module-developer
version: 1.1.0
description: |
  Build production-ready, multi-provider Terraform modules with a strict 8-file structure
  (4 root + 4 wrappers/): resource-prefixed typed variables, count-conditional resources,
  dynamic blocks with the iterator pattern, try/element/concat outputs, heredoc provider
  docs, and a for_each wrapper for batch ops. Generates a README with BEGIN_TF_DOCS /
  END_TF_DOCS markers for terraform-docs, plus .terraform-docs.yml, .tflint.hcl, a
  pre-commit fragment, security scanning (tflint, tfsec/trivy, checkov), and module tests.
  Works with any provider: AWS, Azure, GCP, HuaweiCloud, OCI, DigitalOcean, Cloudflare,
  community providers. Use whenever the user asks to create, review, or refactor a
  Terraform or OpenTofu module, IaC module, or .tf resource, wire terraform-docs, or says
  'make me a terraform module', 'scaffold a tf resource', 'wire up terraform-docs', or
  'add a wrapper for batch ops'. Not for running terraform plan/apply against live
  infrastructure, Helm charts, or CI pipelines.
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
    Terraform 1.3+ (also OpenTofu 1.6+) with any provider. Tested patterns work with AWS,
    Azure, GCP, HuaweiCloud, OCI, DigitalOcean, Cloudflare, and community providers.
---

# Terraform Module Developer

One opinionated module shape, the same for every provider: 4 root files (`main.tf`,
`variables.tf`, `outputs.tf`, `versions.tf`), 4 wrapper files under `wrappers/`, and a
`README.md` whose tables `terraform-docs` injects. The point is predictability: a consumer
who has used one module can use any of them, and validators can check the shape.

When the repo already has modules in a different but consistent shape, match the repo's
existing convention and say where it departs from this one, rather than mixing the two.

## Required structure

```
modules/<service>/<resource>/
├── main.tf            # resource "..." "this", count = var.<prefix>_create ? 1 : 0
├── variables.tf       # all vars prefixed <prefix>_, heredoc descriptions
├── outputs.tf         # try/element/concat for every output
├── versions.tf        # required_version + required_providers (>= lower bound)
├── README.md          # static intro + BEGIN_TF_DOCS / END_TF_DOCS markers
├── tests/             # optional *.tftest.hcl; the validator ignores it
└── wrappers/
    ├── main.tf        # module "wrapper" { for_each = var.items, ... }
    ├── variables.tf   # typed `defaults` + `items` only
    ├── outputs.tf     # output "wrapper" { value = module.wrapper }
    └── versions.tf    # identical to root
```

Repo-root tooling, set up once: `.terraform-docs.yml`, `.tflint.hcl`, and the pre-commit
fragment. Working examples live in a peer tree, `examples/<service>/<resource>/basic/`.

## Workflow

1. **Provider, service, resource.** Ask which provider and version if it isn't clear. The
   prefix is `<service>_<resource>` with hyphens as underscores (`vpc_subnet`).
2. **Scaffold** with `bash scripts/scaffold-module.sh <service> <resource> <provider>
   <provider-version>` instead of hand-writing the 9 files. File-by-file breakdown:
   `references/module-anatomy.md`.
3. **Read the resource's Terraform Registry page** and capture every argument, nested
   block, and exported attribute. Variable descriptions mirror the registry wording.
4. **Fill the module**: `main.tf` with `references/dynamic-blocks.md` for nested blocks,
   `variables.tf` with `references/variable-patterns.md`, `outputs.tf` with
   `references/output-patterns.md`, `wrappers/` with `references/wrapper-pattern.md`.
   Provider quirks (Azure `location`, GCP `labels`, DigitalOcean list tags):
   `references/provider-conventions.md`.
5. **Docs, scanning, tests**: `references/readme-and-terraform-docs.md`,
   `references/security-scanning.md`, `references/module-testing.md`.
6. **Done check**, from the module directory and again from `wrappers/`:
   `terraform fmt -recursive && terraform init -backend=false && terraform validate`, then
   `bash scripts/validate-module.sh <module-path>` at 100%, then
   `terraform-docs -c .terraform-docs.yml <module-path>` fills the tables. If the same
   check still fails after three rounds of fixes, stop and show the user the error.

Reviewing an existing module: start from `references/anti-patterns.md`.

## Available resources

- `references/module-anatomy.md`: the 8-file structure, naming table, file-by-file code.
- `references/variable-patterns.md`: naming, heredoc descriptions, `optional()` object
  types, the `<prefix>_timeouts` object, validation and sensitive variables, file order.
- `references/output-patterns.md`: the `try(element(concat(...), 0), <fallback>)` pattern
  per attribute type, what to output, sensitive outputs.
- `references/dynamic-blocks.md`: `iterator = <name>_cfg`, nested blocks, `can(length())`.
- `references/wrapper-pattern.md`: typed `defaults` + `items`, the `try()` chain, keeping
  the wrapper in sync with root variables.
- `references/readme-and-terraform-docs.md`: README template, markers,
  `.terraform-docs.yml`, pre-commit and CI wiring.
- `references/provider-conventions.md`: per-provider naming, region, tagging, IDs, version
  pinning.
- `references/security-scanning.md`: tflint, tfsec/trivy, checkov, triage order.
- `references/module-testing.md`: `examples/`, `*.tftest.hcl`, mocks, terratest, CI.
- `references/anti-patterns.md`: named anti-patterns with the fix, for reviews.
- `assets/templates/terraform/*.tmpl`: root and wrapper starting points (the scaffolder
  fills them; `.tmpl` so IDE plugins don't parse the placeholders).
- `assets/templates/configs/{terraform-docs.yml,tflint.hcl,pre-commit-fragment.yaml,editorconfig}`:
  repo-root tooling.
- `assets/examples/{simple-module,dynamic-blocks,multi-block,module-test}.md`: worked
  examples (network, storage, firewall, tests).
- `scripts/scaffold-module.sh`: multi-provider scaffolder; refuses to overwrite a module.
- `scripts/validate-module.sh`: 14-check structural score.
- `scripts/setup-tooling.sh`: installs terraform-docs, tflint, tfsec/trivy, checkov.

## Conventions and why

- **Prefix every variable** (`vpc_subnet_name`, not `name`): consumers compose many
  modules, and unprefixed names collide.
- **`count = var.<prefix>_create ? 1 : 0`** on the resource, labelled `"this"`; `for_each`
  only at the wrapper layer. Never both on one resource.
- **Outputs use `try(element(concat(<res>.this.*.<attr>, [<default>]), 0), <fallback>)`**,
  which survives `count = 0`, null attributes, and attributes missing on the lower-bound
  provider version. A direct `.this.id` breaks when the resource is disabled.
- **No `list(any)` / `map(any)` / `type = any`**, wrappers included. Use
  `list(object({...}))` with `optional()`, so a typo or wrong type fails at plan time
  instead of being silently ignored.
- **One `<prefix>_timeouts` object**, not three timeout variables.
- **`data` and `locals` fold into `main.tf`**; extra root `.tf` files break the shape.
- **Provider versions use a `>=` lower bound**, not `~>`; the validator rejects `~>`.
- **Region defaults to `null`** and account-scoping fields (`enterprise_project_id`,
  `compartment_id`) stay optional, so the provider-level config wins and no author's
  environment leaks into a reusable module.
- **Tags merge a `Name` tag** from `<prefix>_name` into consumer tags.
- **terraform-docs owns the tables** between the markers (`mode: inject`); one
  `.terraform-docs.yml` at the repo root.

## Gotchas

- **Dynamic blocks need `iterator = <name>_cfg`.** Without it the block name shadows the
  variable and `rules.value` is ambiguous.
- **`for_each = var.x != null ? var.x : []` is the wrong guard**; use
  `can(length(var.x)) ? var.x : []`.
- **The wrapper is a separate root**: validate it from `wrappers/` too. A typo there is
  invisible when validating the module root.
- **Every new root variable needs two wrapper edits**: a field in both typed objects in
  `wrappers/variables.tf` and a `try()` line in `wrappers/main.tf`. Missing the first
  rejects the field; missing the second makes it unreachable. Neither fails `validate`.
- **Provider field names differ** (`region` vs `location`, `tags` vs `labels`, DigitalOcean
  tags are `list(string)`); mirror the provider, don't normalize.
- **Modules never declare `provider` blocks**, only `required_providers`.
- **Secret outputs and inputs need `sensitive = true`.**
- **`terraform test` with `command = apply` creates real resources**; keep it to a
  sandbox account, gated in CI, and use `mock_provider` for plan-only tests on PRs.
- **README markers missing** means terraform-docs appends or no-ops instead of injecting.
