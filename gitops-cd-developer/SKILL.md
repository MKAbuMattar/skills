---
name: gitops-cd-developer
version: 1.1.0
description: |
  Author production GitOps continuous-delivery setups: the App-of-Apps pattern (ArgoCD or
  Flux) where a root Application spawns child Applications that auto-sync, self-heal, and
  prune; shareable Helm charts with multi-runtime defaults (Node.js, PHP, Java, static),
  HPA, probes, init containers, ingress, HTTPRoute; multi-environment values layout (dev,
  staging, prod, multi-instance, multi-region); and rollout strategies (RollingUpdate,
  Recreate, blue-green, canary). Use this skill whenever the user wants to set up GitOps
  CD, design an App-of-Apps tree, build a sharable Helm chart, structure values.yaml
  across environments, choose a rollout strategy, configure ArgoCD sync waves and
  self-heal, push a chart to an OCI registry, or says "set up ArgoCD", "app-of-apps",
  "GitOps for k8s", "multi-tenant chart", "canary deploy", "progressive delivery", or
  "deploy to multiple envs". Not for the CI side: building images, Jenkinsfiles, GitHub
  Actions workflows, SemVer tagging, or image scanning.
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
    ArgoCD 2.10+ (default target); patterns also map to Flux 2 with `Kustomization` +
    `HelmRelease`. Helm 3.14+. Kubernetes 1.27+. Optional - Argo Rollouts for canary /
    blue-green; Gateway API for HTTPRoute; OCI-capable registry for chart distribution.
---

# GitOps CD Developer

The CD half of the GitOps loop. CI writes a new image tag and digest into a `values.yaml`
in the GitOps repo; a **root Application** renders child Applications; each child renders
a **shareable Helm chart** with **per-environment values** and a **rollout strategy**.
ArgoCD diffs, syncs with server-side apply, self-heals drift, and prunes what left git. No
`kubectl apply` from a pipeline: the cluster is whatever git says. The CI half is the
gitops-pipeline-developer skill.

## Layout

Three trees, in one monorepo or three repos. If the team already has a layout, extend it
rather than introducing a parallel one.

```
gitops/
├── app-of-apps/
│   ├── projects.yaml            # AppProject (security boundary)
│   ├── root-application.yaml    # applied by a human once
│   └── envs/<env>/              # a Helm chart that renders Applications
│       ├── Chart.yaml
│       ├── values.yaml          # which apps to spawn in this env
│       └── templates/apps.yaml
├── helm-chart-template/         # the shareable chart, published to OCI
└── consumer-chart/              # per-app chart depending on the template
    ├── Chart.yaml               # dependency pinned to a version
    └── values-<env>.yaml        # tag, digest, env overrides
```

## Workflow

1. **Discover what exists**: ArgoCD or Flux installs, AppProjects, charts, `values-*.yaml`
   shapes. Default to ArgoCD; Flux 2 uses `Kustomization` + `HelmRelease` for the same
   model. Migrating one to the other is a separate project, not part of this task.
2. **AppProjects** as security boundaries (source repos, destinations, allowed kinds):
   `references/projects-rbac.md`, `assets/templates/argocd/appproject.yaml.template`.
3. **Root Application** pointing at `app-of-apps/envs/<env>/`:
   `assets/templates/argocd/root-application.yaml.template`. Applied by hand once; it then
   manages itself.
4. **Child Applications** rendered by `envs/<env>/templates/apps.yaml`, one per workload:
   `assets/templates/argocd/child-application.yaml.template`. Tree depth, sync waves,
   ApplicationSet: `references/app-of-apps.md`.
5. **Shareable chart** from `assets/templates/chart/` (rename `chart-template`). Its schema
   is runtime-agnostic: deployment, service, ingress, HTTPRoute, HPA, probes, init
   containers, configmap, secrets, service account, security context, scheduling.
   Design rules: `references/helm-chart-design.md`.
6. **Rollout strategy**: RollingUpdate (`maxSurge: 1, maxUnavailable: 0`) for stateless,
   Recreate for single-instance stateful, Argo Rollouts for canary or blue-green:
   `references/deployment-strategies.md`.
7. **Per-environment values**: defaults in `values.yaml`, overrides in
   `values-<env>.yaml`, an `instances:` map for multi-instance:
   `references/multi-environment.md`.
8. **Sync policy**: the templates carry the recommended set (`prune`, `selfHeal`,
   `CreateNamespace`, `PrunePropagationPolicy=foreground`, `PruneLast`, `ServerSideApply`,
   capped retry). Every toggle and when to flip it: `references/sync-policies.md`.
9. **Publish the chart** with `scripts/package-and-push.sh` (lint, package, push to OCI,
   optional cosign signing).
10. **Done check**: `helm lint` and `helm template ... -f values.yaml -f values-<env>.yaml`
    render cleanly for every env, and `argocd app diff` (or `argocd app sync --dry-run
    --prune` when removing anything) shows only the intended changes. If a render or diff
    still fails after three rounds of fixes, stop and show the user the error.

## Available resources

- `assets/templates/argocd/root-application.yaml.template`: the root Application.
- `assets/templates/argocd/child-application.yaml.template`: per-app child.
- `assets/templates/argocd/appproject.yaml.template`: the security boundary.
- `assets/templates/argocd/values-env.yaml.template`: values for spawning N apps per env.
- `assets/templates/chart/`: starter chart (Chart.yaml, values.yaml, deployment,
  statefulset, rollout, service, ingress, httproute, hpa, pdb, configmap, serviceaccount,
  `_helpers.tpl`, NOTES.txt).
- `assets/examples/sample-app/`: worked example (root, dev and prod children, consumer
  chart).
- `scripts/package-and-push.sh`: OCI chart packaging, push, optional cosign sign.
- `references/app-of-apps.md`: tree depth, sync waves, scaling past ~50 apps,
  ApplicationSet, bootstrap order.
- `references/helm-chart-design.md`: schema design, multi-runtime, library vs
  application, image digest helper, versioning.
- `references/deployment-strategies.md`: strategy choice, Argo Rollouts wiring, abort
  criteria.
- `references/multi-environment.md`: env files, instance maps, region axis, render
  testing, `values.schema.json`.
- `references/sync-policies.md`: every sync toggle, retry tuning, server-side vs
  client-side apply, safe pruning.
- `references/projects-rbac.md`: AppProject patterns, ArgoCD RBAC, the four secrets
  shapes.

## Gotchas

- **Never `kubectl apply` child Applications by hand.** The root owns them and will undo
  manual changes; the only hand-applied objects are the AppProjects and the root, once.
- **`prune: true` deletes what you remove from git.** Removing an entry from
  `envs/<env>/templates/apps.yaml` deletes that app's workloads. Preview with
  `argocd app sync --dry-run --prune`, and annotate irreplaceable resources (a one-off
  PVC) with `argocd.argoproj.io/sync-options: Prune=false`.
- **`allowEmpty`: false on the root, true on children.** With `allowEmpty: true` an
  automated sync accepts an empty render and prunes everything; on the root, a
  misconfiguration that renders zero children should fail instead.
- **Server-side apply, not `Replace=true`.** Client-side apply and `Replace` fight
  controllers that own fields: with an HPA, the chart's `replicas` overwrites the HPA's in
  a loop. Use `ServerSideApply=true` plus `ignoreDifferences` on `/spec/replicas`. The
  first SSA sync on an existing cluster may report conflicts; resolve once with
  `--force-conflicts`.
- **Keep `selfHeal: true` on shared envs.** Without it, "quick" `kubectl edit`s
  accumulate into drift. For an incident patch that must survive until the fix lands in
  git, turn it off for that app, temporarily.
- **Production pins images by digest.** CI writes `image.tag` (for humans) and
  `image.digest` (what the kubelet pulls); the chart renders `repo@digest` when set.
- **Pin chart dependencies to an exact version**, not `^0.4` or `~1.2`; a floating range
  lets a chart-only release change production's shape silently.
- **Env values files don't layer on each other.** Prod is `values.yaml` +
  `values-prod.yaml`; nothing from `values-staging.yaml` reaches it. Shared settings go
  in `values.yaml`. Helm merges maps but replaces arrays wholesale.
- **Sync waves order resources within one Application only.** Cross-application ordering
  comes from App-of-Apps levels or ApplicationSet, not waves.
- **No plaintext secrets in the GitOps repo.** Pick one of SealedSecrets, SOPS, External
  Secrets Operator, or Vault Secrets Operator org-wide; the chart reads Secrets via
  `secretKeyRef` and never holds values. An encryption key stored in the same repo counts
  as plaintext.
- **Skip the `default` AppProject.** It allows every source and destination; never use
  `sourceRepos: ["*"]` or a `*` cluster-resource whitelist for workload teams.
- **Cap retries.** `limit: -1` with a persistent failure fills the controller queue and
  blocks other Applications.
- **A missing values key renders an empty field, not an error.** Render every env before
  merging, and add `values.schema.json` so typos fail at render time.
