---
name: git-discipline
description: Enforces the rule that every spec lifecycle phase transition is committed to main before the next phase depends on it. Use at every phase boundary (propose, apply, archive) and before reporting progress to the human.
---

# Git Discipline

The SDD loop is only trustworthy if its state is materialized in git. An
uncommitted proposal, design, or spec is state a future session will silently
forget.

## Rule

**Every phase transition — propose, apply, archive — is committed to `main`
before the next phase depends on it.**

## Commit conventions

- One commit per phase transition, not one giant commit per change.
- Prefix the message with the change id and phase:

  ```
  0001 propose: add publish-site skill
  0001 apply: implement publish-site skill
  0001 archive: fold specs.md into living spec
  ```

- If a phase has multiple logical pieces, keep them small but still
  registered under the same change id.

## Before reporting done

1. `git status` clean (or contain only files intentionally staged for the
   current phase commit).
2. `git log` root shows the phase commits in order on `main`.
3. No in-flight state that a fresh session would interpret as "already done".

## Exceptions

- Authorization to push is human-owned. Prepare and stage the commits; ask the
  human to push when your session lacks push credentials.