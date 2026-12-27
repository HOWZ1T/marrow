# Marrow board

One line per feature. A feature moves from **Todo** to **In progress** when work starts, and to **Done**
in the same commit that finishes it. That commit gets a tag, so any feature is a point to go back to:
`git switch --detach done/NAME` to look, `git revert` to take one out.

## In progress

Nothing right now.

## Todo

### Proposed, from the research on agent-first IDEs

These aren't agreed yet. Accept, drop or reorder them.

- [ ] **Blood tools for agents.** A tool server that any coding agent can use, giving it Blood's own answers:
  one definition's source, who uses it, checks, tests and the matching guide page.
- [ ] **Check gate.** After each agent turn Marrow runs the checks and tests itself, and decides pass or fail.
- [ ] **Agent panel.** Talk to an existing agent, such as Claude Code or Codex, inside Marrow.
- [ ] **Checkpoints.** A restore point before every agent turn.
- [ ] **New access first.** Review starts with what the change can now reach: files, network, other programs.
- [ ] **Safe runs.** Tests an agent wrote run without real disk or network, and Git runs without a project's hooks.
- [ ] **Contract first.** The agent proposes signatures, access and test names. You approve those before it writes code.
- [ ] **Review by definition.** See changed functions with their callers, not only changed lines.
- [ ] **Counterexample cards.** A failing input found by fuzzing, kept with a button that replays it.

### Also planned

- [ ] **Find references**, now that `blood show --callers` can answer it.
- [ ] **Rename across files**, checked by the compiler.
- [ ] **Terminal panel.**
- [ ] **Completion.**
- [ ] **Vim mode.**
- [ ] **Pictures in the Markdown preview.**
- [ ] **Git branches and staging part of a file.**

## Done

- [x] **Markdown preview.** An add-on that renders Markdown beside the code, and updates as you type. `done/markdown-preview`
- [x] **Brand.** The Marrow name, logo, icon and themes. `done/brand`
- [x] **Editor.** Files, definitions by type, checks and tests on save, Git, plugins, start screen. `bide-0.1`
