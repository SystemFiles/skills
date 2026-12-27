---
name: review-plan
description: Use when asked to review one or more plan documents or diagrams of a plan for issues, gaps, blockers or open questions.
argument-hint: '[plan or diagram path ...]'
---

# Review a plan

Review each plan or diagram given and answer: **are there any issues, gaps, blockers, or open questions in the plan?**

## 1. Get the plans

The plans and diagrams are the paths (or `@` mentions) in the arguments: `$ARGUMENTS`

- One or more may be given; review every one.
- If none is given, ask the user which plan(s) or diagram(s) to review, using the agent's structured question tool if it has one.
- If a path does not exist, say so and ask for the right one before going on.
- A diagram given on its own is reviewed with the plan it draws: find that plan from the diagram's links, titles and names, or files next to it that link to it. If no plan can be found, review the diagram on its own against the code, and say that no plan was found.

## 2. Read the plans and what they rely on

- Read each plan in full.
- Read what it links to or depends on: other plans, research docs, and the code, config, roots and docs it names. Check each claim it makes about the current state ("X does Y today", "built in MR N", file paths, function names, constants) against the repo. A plan's claims about code are only findings once checked.
- Read every diagram associated with the plan: those it embeds or links to, those given with it, and any elsewhere in the repo that names or links to the plan.
- Follow the repo's own instructions (for example CLAUDE.md, AGENTS.md, CONTRIBUTING.md) for what a plan must cover, such as doc updates, changelog entries, release and apply order, and commit, branch and issue-reference conventions.
- For several plans, or a large plan, you may delegate reading the code to a subagent per plan; give it the plan's claims to check, not your conclusions.

## 3. Look for

- **Issues**: claims that are wrong against the code, contradictions within the plan or between sections (Decisions vs Steps vs Risks), security or correctness flaws in the design.
- **Gaps**: work the goal needs that no step does (tests, docs, changelogs, migrations, teardown, rollback, consumers in other repos), missing edge cases, undefined behavior.
- **Blockers**: anything a step waits on (another plan, an apply, a release, another team, an access grant), and ordering problems, such as a release that ships before the apply it needs.
- **Open questions**: decisions the plan leaves unmade or implicitly assumes, and stale status lines, dates or MR references.
- **Commits and MRs** (MR here means a merge request or pull request): the plan must say where work is committed and where an MR is opened.
  - Each step, or each coherent change within a step, ends in a commit that leaves the tree passing its checks (format, lint, tests), with a message in the repo's commit convention (and an issue reference when the plan names an issue and the convention asks for one). Flag steps with no commit point, and steps so large or mixed that one commit would bundle unrelated changes.
  - Each shippable unit of work, one that can be reviewed, merged and released or applied on its own without breaking the default branch, ends in an MR, with its branch named (with the issue key when the plan names an issue and the convention asks for one). Flag MRs that would merge a half-done feature or a broken state, and units split across MRs that cannot merge alone. Check that the MR boundaries follow the apply and release order, for example an infra change merged and applied before the release that relies on it.
  - The plan uses the fewest MRs that keep each one reviewable and the default branch working. Every MR adds review, pipeline and rebase overhead, so a commit is the unit for small, repetitive work (one commit per module, move or file group), and an MR the unit for a boundary. Flag plans with one MR per small step (for example "one MR per module" across many modules), and suggest grouping steps into fewer MRs, each listing its commits, where an MR ends only where it must:
    - work that can land any time, such as tests or tooling that change no behavior, together in one early MR, in parallel with anything;
    - prerequisites the later MRs build on, before them;
    - a step that settles a contract, design or pattern the rest apply, alone, so review can change it before others copy it;
    - repetitive work in a few MRs by size or theme, each leaving a working state that can stop there;
    - enforcement (lint rules, checks that fail the build) last, once the tree already meets it;
    - an apply or release the next MR needs.
  - For grouped MRs that touch many files, check the plan says how to keep them landable: land each right after a release, announce it, and make mechanical moves with a script kept in the MR description, so a rebase reruns it instead of resolving conflicts by hand. Flag a "Rebase pain" or similar risk that the MR count and this mitigation do not answer.
  - Each MR is small enough to review. People lose track of a large diff, and an automated reviewer that puts the whole diff in one prompt may cut it or skip it. Check the repo's CI for an automated review job and any diff-size limit it sets, and note how it cuts an oversized diff (for example in path order, which may keep generated files and drop the code). In a stack, each MR's diff is against the MR below it.
    - Estimate each MR's diff from what it changes, and flag an MR likely to pass about three quarters of the review job's limit, or, with no limit, one too large to review in one sitting. The bulk usually comes from generated or mechanical files rather than code: snapshot or golden files that expand a large fixture, a migration run through a command, docs across many pages, or a rename touching many files.
    - Suggest, in this order:
      1. Shrink whatever generates the bulk, in an earlier MR. For example, trim a fixture to one case of each kind, so every snapshot it feeds stays small from then on.
      2. Give a mechanical change that can land alone (a rename, or a migration a command runs) its own MR, before or after the behavior change.
      3. Put docs in the MR right after the change. If the repo asks for docs in the same MR as the change, do this only when the plan says the two merge back to back with no release between them, so any release is cut from the later MR and carries the docs.
    - Flag a split that separates a behavior change from the snapshots and tests that prove it: that MR could not merge alone.
    - The plan should have whoever implements it measure each MR before opening it, with `git diff <target>...HEAD | wc -c`.
- **Diagrams**: each diagram associated with the plan shows its outcomes and key implementation phases, not every detail.
  - Outcomes: what changes for its readers, best as a before/after comparison of the current and target state. Flag a diagram that draws only the target state, or the mechanics without the result.
  - Phases: the key implementation phases in order, with the MR, apply or release that ends each. Flag phases that do not match the plan's steps and MRs, and diagrams so detailed (every file, job or function) that the outcome and phases are lost.
  - Flag a diagram that contradicts the plan or the code, or is stale against the plan's current steps or status. Flag a plan whose change is large enough to need a before/after or phase diagram but has none.
- With several plans: conflicts, overlaps or ordering dependencies between them, and steps that could share one apply or release.

## 4. Report

Per plan, a heading with its path (and the path of each diagram reviewed with it), then findings grouped under **Issues**, **Gaps**, **Blockers**, **Commits and MRs**, **Diagrams** and **Open questions**, most important first. Each finding:

- cites the plan section or diagram element (and `file:line` in the code when relevant),
- says what is wrong or missing and why it matters,
- suggests a fix or the question to settle.

Leave out a group with nothing in it, and say plainly if a plan has no findings. Mark a finding you could not verify as unverified. End with cross-plan findings when there are several plans.

Do not edit the plans or diagrams unless asked; offer to apply the fixes afterwards.
