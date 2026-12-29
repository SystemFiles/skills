---
name: write-plan
description: Use when the user asks to write, edit, approve, or finish an implementation plan or its diagram in this repo, or asks to plan out a feature or capability.
---

# Write a plan

A plan is two files with the same name:

- `docs/plans/<N>-<name>.md`: for agents. Start from
  [resources/plan-template.md](resources/plan-template.md).
- `docs/diagrams/<N>-<name>.html`: the same plan for humans.

`N` is the next unused integer, without zero-padding. Check `docs/plans/` and
open PRs. `<name>` is short kebab-case.

## Steps

1. **Research.** Read the issue, the ADRs, the code, and open PRs. Check live
   systems read-only. Verify every claim about the current state.
2. **Settle decisions.** Ask 1-2 questions at a time. If the work needs a
   decision that belongs in an ADR, stop and use the `write-adr` skill first.
3. **Write the plan** from the template.
4. **Draw the diagram** from the plan.
5. **Check.** Compare the plan with the code and the diagram with the plan,
   and fix what's wrong. Never run the `review-plan` skill yourself; the user
   runs it when they want it.
6. **Hand over.** Give the user the diagram's path, open it in their default
   browser, and revise both files until they are happy.
7. **Ask for approval.** Only an explicit yes counts. Ask again when they want
   to open the PR if they haven't said. Don't start the work before approval.
8. **Commit** both files alone: `docs(plan): <N> <title>`, bookmark
   `plan/<N>-<name>`. Open a PR with the `github-pr` skill when asked.

## Plan

- **Level of detail:** two people following it would build the same design.
  Leave out step-by-step commands, full manifests, and values that code will
  own.
- **Slices:** each is a thin, working piece that ends in one PR and can merge
  without breaking `main`. Use the fewest PRs that stay reviewable; smaller
  steps are commits.
- **Order:** say what each slice waits on, such as a merge, release, apply, or
  human step.
- **Size:** flag a slice whose diff is too big to review in one sitting, and
  count generated files separately.
- **Coverage:** include tests, docs, and rollback, or say why they aren't
  needed.
- No checkboxes or progress notes.

## Diagram

One HTML file with inline CSS, SVG, and JavaScript that opens offline. No
external dependencies, and no design system or design skill. Link to the plan.

Start with the high-level goals of the work, then gradually drill down in
detail as the user scrolls. Stay high-level, but the diagram can cover the
patterns and architecture used to implement the plan.

Make a high-fidelity diagram, not a rough box-and-arrow wireframe:

- **Its own look:** choose the layout, colors, type, and visuals that suit this
  plan's subject. Don't copy another plan's diagram or keep a shared template.
- **Styling:** clean visual hierarchy, crisp typography, intentional spacing
  and alignment, cleanly routed connectors, and legible labels. Color-code
  changes, states, and kinds of flow, and explain the colors.
- **Icons:** inline SVG icons for components, people, and warnings.
- **Interactivity:** where it helps the reader understand, such as stepping
  through the phases to watch the system change, clicking a part for details,
  or playing out a risky step.
- **Animated lines:** where data, traffic, or control moves between parts. The
  animation shows direction, and different kinds of flow look different.

Interaction adds depth but never hides goals, phases, human steps, or risks.
Controls work from the keyboard, and motion can be paused and respects
`prefers-reduced-motion`.

Keep it to outcomes and phases, not every file. It can simplify the plan but
adds nothing to it. Leave `status` out. Before handing over, use it in a
browser: click every control, and look at each state on a wide and a narrow
window. No errors, clipped text, overlaps, or lines through labels.

Make it quick to edit: keep the plan's content in one data block at the top,
apart from the styling and drawing code, and compute positions and connectors
instead of placing them by hand. For a small edit, change only the lines that
differ and check only the parts they affect.

## Change a plan

- An edit to the plan or the diagram changes both, in one commit with nothing
  else in it. If they disagree, ask which is right.
- During the work, change the content only when the work deviates from it.

## Finish a plan

When the last slice is live and its checks pass, update the plan and diagram
with any remaining deviations. Then ask the user before setting
`status: done`, in its own commit. After that, never change either file, even
to fix links. Later work gets a new plan.
