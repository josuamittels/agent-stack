---
name: "ship"
description: "Ship a reviewed change by following the target repository's release, changelog, test, and Git workflow. Use when asked to ship, release, push, or create or update a pull request."
version: "0.11.0"
created: "2026-10-26"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Garry Tan"
  - "Peter Steinberger"
  - "Git"
  - "GitHub"
  - "GitLab"
type: "skill"
status: "experimental"
---

# Ship

Prepare and deliver a requested change through the target repository's release workflow. Use the repository's own version source, changelog, checks, branch policy, and hosting platform. A request to ship authorizes only the delivery boundary the user asked for; it does not authorize an unrelated merge, tag, deployment, or publication.

## Scope

Use when the user asks to ship or release work, push changes, or create or update a pull request or merge request.

For a changelog-only request, use [Update Changelog](../update-changelog/instructions.md). For Agent Stack repositories, read [Release Agent Stack](../release-agent-stack/instructions.md) to apply its local version and delivery rules.

### Boundaries

- Do not assume a `VERSIONS.md`, `CHANGELOG.md`, SemVer, a GitHub remote, or a pull request workflow. Discover and follow the target repository's instructions.
- Do not overwrite or include unrelated staged, unstaged, or untracked work. Do not use broad staging commands without reviewing their full scope.
- Never force-push, silently change the requested target, or claim a pending or unavailable check passed.
- Do not merge, tag, deploy, or publish unless the user requested that action and the repository's policy permits it.
- A skill invocation does not grant host permissions or credentials. Stop at the first unavailable authorization or capability needed for the requested path.

## Inputs

Use the user’s requested change and delivery boundary, repository root, available worktree and Git state, repo instructions, release metadata, declared checks, and available host tools. Resolve the repository root before reading project-level release files.

Read the target repository’s `AGENTS.md` and relevant contribution, release, CI, branch, and pull-request instructions. Read this stack’s [Git guide](../../guidelines/git/reference.md) for branch, staging, commit, push, and recovery defaults; [Versioning guide](../../guidelines/versioning/reference.md) when a version change is relevant; and [Changelog guide](../../guidelines/changelog/reference.md) when maintaining release notes. Project instructions and the user’s explicit request take precedence.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for delivery plans and pull request descriptions.

### 1. Establish the repository and delivery request

Inspect the repository root, current branch, staged and unstaged changes, untracked paths, recent history, remotes, and any unfinished merge or rebase. Preserve all existing work. Stop if the repository has an unresolved merge or rebase, the current checkout cannot be identified safely, or the requested changes cannot be separated from unrelated work.

Read project instructions and detect the hosting platform and available authenticated CLI. Identify the requested destination: local commits, a topic-branch push, a direct push to an integration branch, or a pull/merge request. Follow the user’s explicit destination only when repository policy permits it. If the destination, base branch, or authorization is unclear and changes the required Git operation, ask before publishing.

For this Agent Stack repository only, require both the root `AGENTS.md` marker `agent-stack:entry` and the expected `VERSIONS.md`, `map.mmd`, `src/skills/`, and `src/guidelines/` paths before invoking the repository-specific discipline. If either identity check fails, do not apply Agent Stack release rules.

### 2. Inspect the change and project release sources

Define the exact change set from the request, current diffs, and relevant history. Do not treat every checkout change as in scope. Identify the authoritative version source and scheme, the canonical changelog and its release format, the target branch, and any repository release procedure. Do not assume commit messages alone establish user-facing change facts.

Invoke [Update Changelog](../update-changelog/instructions.md) for every requested ship operation, passing the verified change set, intended version or section, and evidence for each candidate entry. Let the discipline omit routine or internal changes and follow the repository's established convention. If the repository has no changelog, do not create one or invent a version unless the user requests it or repository instructions require it.

When the Agent Stack identity checks pass, read [Release Agent Stack](../release-agent-stack/instructions.md). Apply it after the commit plan is established in step 5 so it can calculate the version sequence for the actual groups. Do not repeat its stack version decision or apply its status gate to another repository.

### 3. Prepare release metadata

Change a project version only when the user requests a release or the repository's release procedure requires one. Keep the existing version source authoritative. Apply the project's documented scheme; use the linked Versioning guide only when SemVer or standalone-file policy applies. For other schemes, preserve their actual labels and rules.

If the version source is absent, contradictory, malformed, or does not establish the bump needed for the requested release, stop before changing it and ask for the missing decision. Do not silently select patch as a default. Update the release date only when the actual release date is known. Keep version, changelog heading, and tag aligned when the repository's procedure requires those values to agree.

### 4. Discover and run required checks

Inspect repository instructions, CI workflows, manifests, and test configuration to find declared build, test, lint, documentation, and generated-file checks that apply to the change. For a confirmed Agent Stack repository, identify these checks now and run them in step 5 after Release Agent Stack has finalized the matching release state and Ship has rebuilt the stack. For other repositories, run the relevant local checks against the final candidate after source and release-metadata edits. Use existing dependencies and documented commands; do not install tools or invent substitute checks without authorization.

Record each check’s exact command or host check name, result, and commit or content it covered. Treat results as `passed`, `failed`, `pending`, `skipped`, or `unavailable`. If a required check fails, repair only within the authorized change and rerun it. If it remains failed, stop before committing or publishing. If a required check cannot run, report the gap and stop before publishing unless the user explicitly accepts that specific gap. A repository with no applicable checks may proceed after recording that none were declared.

After creating or updating a hosted request, inspect its checks on the latest head commit. Report pending, failed, skipped, and unavailable checks as such. Do not claim successful delivery while a required check is failing or unknown.

### 5. Prepare and review commits

Do not create a Git branch unless the user explicitly asks for one. Work on the current branch when it is safe and repository policy permits it. If the requested delivery requires a new branch and the user has not asked for one, stop before creating it and ask for explicit authorization. Reuse an appropriate existing branch when its target is clear and it contains no unrelated changes. For direct integration-branch pushes, verify the exact branch and repository policy before proceeding.

Before staging, make a short ordered commit plan whenever the change set has multiple themes. Give each group one purpose, list its paths or hunks, include the companion changes it needs, and order groups by dependency. Keep a move with its required reference updates, a feature with its route and supporting docs, and tests with the behavior they verify. Put independently reviewable outcomes in separate commits; do not hide them in one omnibus commit or split one coherent outcome across arbitrary file-type commits. One commit is appropriate when the whole change set serves one purpose.

For an Agent Stack release, each planned non-empty commit is a separate stack revision. Calculate the stack version increment for that commit's change group and include the corresponding `VERSIONS.md` version and inventory state in the same commit. Do not defer one aggregate version bump or inventory refresh to a final release-record commit after multiple implementation commits. A commit must not contain only a version bump; include the bump with the change it records. Apply the repository's normal coordinated release metadata rules for other repositories. Stage explicit paths or hunks for one planned group at a time. Review the complete staged diff, `git diff --cached --check`, and staged file list before each commit. After each commit, compare the remaining changes with the plan. If unrelated staged work cannot be kept out of a commit, stop before committing and ask the user to separate the index. Never create an empty commit.

When the Agent Stack identity checks pass, now invoke [Release Agent Stack](../release-agent-stack/instructions.md) with the ordered commit plan, exact paths or hunks for each group, current release metadata, and Git state. Apply its sequential version decisions and inventory snapshot to each matching commit. Record each planned commit's resulting stack version before staging.

For each planned Agent Stack commit, have Release Agent Stack finish its package-build step after the matching source changes, version and inventory state, map/router updates, and user documentation are settled. It runs `npm run build` and the full `npm run build:preview`, then runs `npm run package` when stack status is experimental, stable, or deprecated. Stable stacks require version `1.0.0` or later; experimental stacks may ship at `0.y.z`. This produces individual and full-stack ZIPs, native plugin packages, marketplace catalogs, and checksums locally. Experimental and stable components ship with their lifecycle labels intact; draft components and consumers with draft required/conditional dependencies are excluded. Draft stacks receive preview packages only. An empty shipping catalog is valid for development builds but blocks release packaging.

Review the returned build evidence and output paths. Include generated `skills/` and `docs/installation.generated.md` changes in the matching commit; leave ignored `dist/` artifacts local. Verify each generated distribution's `SHA256SUMS` against its archive bytes. Then run the required checks discovered in step 4, including `npm run check:generated` and `npm run check:packages`, against the packaged candidate before staging or committing. Do not rerun completed package builds when the returned evidence covers the unchanged candidate. If source, catalog, version, or documentation changes affect generated output, repeat the package-build step and affected checks before committing. Stop before committing or pushing if a required build, package, checksum, or check fails or cannot run. Building packages does not authorize an upload, tag, GitHub Release, marketplace submission, or lifecycle change. Other repositories continue to use their own declared build procedure.

Use the project’s commit format. If none exists, default to `type(scope): description` with optional scope, as described in the Git guide. Report each created commit and its included paths.

### 6. Push or create the requested hosted request

Before pushing, inspect the destination remote, outgoing commits, complete base-to-head diff, and target branch. Use a dry-run push only if it is supported and has no hidden side effects; do not use a PR/MR dry-run as proof that no branch push can occur. Push only the intended ref, set upstream for a new topic branch, and never force-push.

For a direct branch push, push only when explicitly requested or required by the repository’s release procedure and permitted by its branch rules. If the push is rejected, do not rewrite history or switch destinations silently; inspect the reason and resolve it under repository policy.

For a pull request or merge request, confirm the host CLI and authentication before publishing. Check for an existing request from the branch and update it only as needed; otherwise create one with a concise title and a body that summarizes the change, checks, and known gaps. Do not let the host CLI perform an implicit push; push the reviewed ref explicitly, then create or update the request. If the request cannot be created after the branch push, report the pushed branch and failure without attempting destructive cleanup.

After a successful Agent Stack push, complete the global Codex refresh returned by Release Agent Stack when the user or repository instructions authorize it. Use its pushed-revision shipping catalog, source-scoped installation, and file verification procedure. Treat a required refresh failure as unfinished work and report it separately from the successful push. Reuse standing authorization without asking again.

Stop at the user’s requested or repository-defined boundary. Do not merge or publish a release just because the PR is open or its checks are green.

### 7. Report the delivery

Report the repository and target, release version and changelog updates if applicable, checks with their actual results, commit IDs, pushed ref, PR/MR URL, and any unavailable or pending work. Include required Codex installation or refresh results, source revision, package names, actual paths, and verification gaps. Distinguish local commits from pushed commits and a created request from a merged or published release.

Include a machine-readable evidence object in the completion record when it helps verify delivery or when repository policy requires it:

```json
{
  "repository": {
    "agent_stack_identity": false,
    "stack_status": "not_applicable"
  },
  "release": {
    "version_changed": false,
    "inventory_synced": false,
    "no_changes": false
  },
  "checks": [],
  "actions": []
}
```

Use the actual identity result and lifecycle status; list each check with `required`, `status`, `phase` (`prepublish` or `remote`), and covered `head_sha` where available. List completed Git or hosting actions as objects with an `action` field such as `commit`, `push`, `create_pr`, `update_pr`, `merge`, or `tag`. For Agent Stack releases, include `release.component_frontmatter` as the path/version/status values read from eligible component frontmatter, so the inventory can be independently compared. Set `release.no_changes` to true only when the requested change set is empty. Do not report an action that did not occur.

### 8. Validate the completed delivery

Ship performs these completion checks directly against the final candidate and delivery evidence before reporting success:

- Re-read the authoritative version source and changelog section. Confirm their version, date, and release notes agree wherever the project requires them to.
- Compare the requested change set with the final staged diff and committed diff. Confirm unrelated work was excluded and no empty commit was created.
- Confirm every required local check passed against the final candidate. If any source or metadata changed after a check, rerun that check. Keep skipped, unavailable, failed, and pending results distinct from passed results.
- For a hosted request, confirm its target and latest head commit. Check remote status against that exact head and report any pending, failed, skipped, or unavailable checks accurately.
- For Agent Stack, recheck that the identity gate was satisfied, the component inventory matches current frontmatter, and the completed Git actions match the lifecycle route returned by Release Agent Stack.
- For an authorized Agent Stack Codex refresh, confirm newly shipped skills and existing shipping packages are globally installed from the pushed revision, with installed file contents verified. Keep a failed refresh distinct from successful Git delivery.
- Confirm the final state is the one requested: local commit, pushed branch, open PR/MR, merged change, or published release. Do not report a later state than the evidence supports.

If a mismatch appears, repair it within the authorized scope, rerun affected checks, and repeat this validation. If it cannot be resolved safely, stop and report the mismatch and current delivery state.

## Output

Return the completed commits and delivery state, version/changelog updates, applicable checks and their evidence, hosted request URL when created, and unresolved blockers. State whether work is local, pushed, under review, merged, or released. Never call a pending state complete.
