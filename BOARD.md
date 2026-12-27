# Marrow board

One line per feature. A feature moves from **Todo** to **In progress** when work starts, and to **Done**
in the same commit that finishes it. That commit gets a tag, so any feature is a point to go back to:
`git switch --detach done/NAME` to look, `git revert` to take one out.

## In progress

Nothing right now.

## Todo

### Reviewing agent changes, in order

How each one works is in [docs/agent-review.md](docs/agent-review.md).

- [ ] **Accept and reject.** By block, definition, file or everything. Partial accepts are checked, and can be undone.
- [ ] **Notes.** Change requests and questions, sent together or at once. Any note can become a rule in `AGENTS.md`.
- [ ] **Blood tools for agents.** A tool server that any agent can use: read and answer notes, one definition's source,
  who uses it, checks, tests and the matching guide page.
- [ ] **Safe runs.** Tests an agent wrote run without real disk or network, and Git runs without a project's hooks.
- [ ] **Check gate.** Marrow runs the checks and tests itself after each round. Failures warn before you accept.
- [ ] **New access first.** Review starts with what the change can now reach: files, network, other programs.
- [ ] **Fix it yourself.** Edit a proposal in the review, and the agent is told what you changed.
- [ ] **Agent panel.** Start and talk to an existing agent, such as Claude Code or Codex, inside Marrow.
- [ ] **Finish.** A summary, a commit of the accepted pieces, and going back to before any round.

### Proposed, from the research on agent-first IDEs

These aren't agreed yet. Accept, drop or reorder them.

- [ ] **Contract first.** The agent proposes signatures, access and test names. You approve those before it writes code.
- [ ] **Counterexample cards.** A failing input found by fuzzing, kept with a button that replays it.

### Also planned

- [ ] **Test coverage.** After a test run, how much of each file and folder the tests reach, with a way to jump to the
  code they don't. Tests themselves don't count.
- [ ] **Find references**, now that `blood show --callers` can answer it.
- [ ] **Rename across files**, checked by the compiler.
- [ ] **New, rename and delete files** in the file tree and the File menu.
- [ ] **Completion.**
- [ ] **Vim mode.**
- [ ] **Pictures in the Markdown preview.**
- [ ] **Git branches and staging part of a file.**

## Done

- [x] **Terminals.** As many as you like in the bottom panel, for shells, full-screen programs and agents. `done/terminal`
- [x] **Review screen.** An agent's changes by definition, side by side or inline, who uses what changed, and only what's new
  since you last looked. `done/review-screen`
- [x] **Modules.** The editor, panels, start screen, commands and project are separate packages with their own state, and only
  the shell touches files and programs. `done/modules`
- [x] **Shortcut profiles and autosave.** Change any shortcut, keep sets of them, and files that save themselves.
  `done/shortcuts-and-autosave`
- [x] **Menu bar, Markdown modes and mouse scrolling.** Menus that plugins can add to, Edit, Split and Preview buttons, and
  scroll bars you can drag. `done/menus-and-scrolling`
- [x] **Proposals.** An agent's work lives in a separate copy of the project, so your files don't change until you accept. `done/proposals`
- [x] **Markdown preview.** An add-on that renders Markdown beside the code, and updates as you type. `done/markdown-preview`
- [x] **Brand.** The Marrow name, logo, icon and themes. `done/brand`
- [x] **Editor.** Files, definitions by type, checks and tests on save, Git, plugins, start screen. `bide-0.1`
