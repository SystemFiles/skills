---
status: not-done
date: {YYYY-MM-DD}
---

# {N}. {title: the outcome, in a few words}

Diagram: [{N}-{name}.html](../diagrams/{N}-{name}.html)
Issue: {link, or "none"}
ADRs: {links}

## Goal

{2-3 sentences: what changes, for whom, and what done looks like.}

## Current state

{Checked facts that shape the work. Link to files and ADRs.}

## Design

{How the parts connect, which areas change, and choices too small for an ADR.
Add an ASCII diagram if it helps.}

## Slices

### Slice 1: {outcome}

* **PR:** {branch name and Conventional Commits title}
* **Waits on:** {merge, release, apply, or "nothing"}
* **Changes:** {what gets built and where}
* **Commits:** {one message per coherent change}
* **Human steps:** {exactly what and where, or "none"}
* **Checks:** {how to see that it works}
* **Size:** {rough diff size, generated files counted separately}

### Slice 2: {outcome}

{...}

## Risks and rollback

* {risk}: {how to avoid it, and how to undo it. Name any point of no return.}

## Out of scope

* {what this plan leaves out on purpose}

## Open questions

{Questions for the user. Remove this section once they are settled; a plan
can't be approved with open questions.}
