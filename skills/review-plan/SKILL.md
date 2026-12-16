---
name: review-plan
description: Use when asked to review one or more plan documents (for example docs/plans/*.md) for issues, gaps, blockers or open questions.
argument-hint: '[plan path ...]'
---

# Review a plan

Review each plan given and answer: **are there any issues, gaps, blockers, or open questions in the plan?**

## 1. Get the plans

The plans are the paths (or `@` mentions) in the arguments: `$ARGUMENTS`

- One or more may be given; review every one.
- If none is given, ask with `AskUserQuestion` which plan(s) to review. Offer the most recently changed files in `docs/plans/` of the current repo as options (`ls -t docs/plans/*.md`), with `multiSelect: true`. If there is no `docs/plans/`, ask for the paths.
- If a path does not exist, say so and ask for the right one before going on.

## 2. Read the plans and what they rely on

- Read each plan in full.
- Read what it links to or depends on: other plans, research docs, and the code, config, roots and docs it names. Check each claim it makes about the current state ("X does Y today", "built in !N", file paths, function names, constants) against the repo. A plan's claims about code are only findings once checked.
- Read every diagram associated with the plan: those it embeds or links to, and any in the repo (for example `docs/diagrams/`) that names or links to the plan.
- Follow the repo's own instructions (CLAUDE.md, AGENTS.md, CONTRIBUTING.md) for what a plan must cover, such as doc updates, changelog entries, release and apply order.
- For several plans, or a large plan, you may delegate reading the code to an `Explore` agent per plan; give it the plan's claims to check, not your conclusions.

## 3. Look for

- **Issues**: claims that are wrong against the code, contradictions within the plan or between sections (Decisions vs Steps vs Risks), security or correctness flaws in the design.
- **Gaps**: work the goal needs that no step does (tests, docs, changelogs, migrations, teardown, rollback, consumers in other repos), missing edge cases, undefined behavior.
- **Blockers**: anything a step waits on (another plan, an apply, a release, another team, an access grant), and ordering problems, such as a release that ships before the apply it needs.
- **Open questions**: decisions the plan leaves unmade or implicitly assumes, and stale status lines, dates or MR references.
- **Commits and MRs**: the plan must say where work is committed and where an MR is opened.
  - Each step, or each coherent change within a step, ends in a commit that leaves the tree passing its checks (format, lint, tests), with a conventional-commit message (and a Jira `Refs:` line when the plan names an issue). Flag steps with no commit point, and steps so large or mixed that one commit would bundle unrelated changes.
  - Each shippable unit of work, one that can be reviewed, merged and released or applied on its own without breaking `master`, ends in an MR, with its branch named (with the Jira key after its type when the plan names an issue). Flag MRs that would merge a half-done feature or a broken state, and units split across MRs that cannot merge alone. Check that the MR boundaries follow the apply and release order, for example an infra change merged and applied before the release that relies on it.
  - The plan uses the fewest MRs that keep each one reviewable and `master` working. Every MR adds review, pipeline and rebase overhead, so a commit is the unit for small, repetitive work (one commit per capability, move or file group), and an MR the unit for a boundary. Flag plans with one MR per small step (for example "one MR per module" across many modules), and suggest grouping steps into fewer MRs, each listing its commits, where an MR ends only where it must:
    - work that can land any time, such as tests or tooling that change no behavior, together in one early MR, in parallel with anything;
    - prerequisites the later MRs build on, before them;
    - a step that settles a contract, design or pattern the rest apply, alone, so review can change it before others copy it;
    - repetitive work in a few MRs by size or theme, each leaving a working state that can stop there;
    - enforcement (lint rules, checks that fail the build) last, once the tree already meets it;
    - an apply or release the next MR needs.
  - For grouped MRs that touch many files, check the plan says how to keep them landable: land each right after a release, announce it, and make mechanical moves with a script kept in the MR description, so a rebase reruns it instead of resolving conflicts by hand. Flag a "Rebase pain" or similar risk that the MR count and this mitigation do not answer.
  - Each MR is small enough for the `AI review MR` job. The job puts the MR's whole diff against its target branch into one prompt, and it has no path filter: `gitlab-generated` collapses the goldens for people but not for the reviewer. A diff of 668 KB overflowed the prompt and got no review. A diff over `MAX_DIFF_BYTES` (400 KB by default) is cut at that byte count in path order, which keeps `src/__fixtures__/golden/` and drops `src/capabilities/`. In a stack, each MR's diff is against the MR below it.
    - Estimate each MR's diff from what it changes, and flag an MR likely to pass about 300 KB. The bulk usually comes from generated or mechanical files rather than code: goldens that expand a large fixture, a fixture migration run through a command, docs across `public/`, or a rename touching many files.
    - Suggest, in this order:
      1. Shrink whatever generates the bulk, in an earlier MR. For example, trim a fixture to one case of each kind, so every golden it feeds stays small from then on.
      2. Give a mechanical change that can land alone (a rename, or a migration a command runs) its own MR, before or after the behavior change.
      3. Put docs and skills in the MR right after the change, but only if the plan says the two merge back to back with no release between them, since CONTRIBUTING.md asks for docs in the same MR. A release branch cut for candidates then comes from the later MR, so it carries the skills.
    - Flag a split that separates a behavior change from the goldens and tests that prove it: that MR could not merge alone.
    - The plan should have whoever implements it measure each MR before opening it, with `git diff <target>...HEAD | wc -c`.
- **Diagrams**: each diagram associated with the plan shows its outcomes and key implementation phases, not every detail.
  - Outcomes: what changes for its readers, best as a before/after comparison of the current and target state. Flag a diagram that draws only the target state, or the mechanics without the result.
  - Phases: the key implementation phases in order, with the MR, apply or release that ends each. Flag phases that do not match the plan's steps and MRs, and diagrams so detailed (every file, job or function) that the outcome and phases are lost.
  - Flag a diagram that contradicts the plan or the code, or is stale against the plan's current steps or status. Flag a plan whose change is large enough to need a before/after or phase diagram but has none.
- With several plans: conflicts, overlaps or ordering dependencies between them, and steps that could share one apply or release.

## 4. Report

Per plan, a heading with its path, then findings grouped under **Issues**, **Gaps**, **Blockers**, **Commits and MRs**, **Diagrams** and **Open questions**, most important first. Each finding:

- cites the plan section (and `file:line` in the code when relevant),
- says what is wrong or missing and why it matters,
- suggests a fix or the question to settle.

Leave out a group with nothing in it, and say plainly if a plan has no findings. Mark a finding you could not verify as unverified. End with cross-plan findings when there are several plans.

Do not edit the plans unless asked; offer to apply the fixes afterwards.
