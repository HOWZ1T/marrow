# Hemogen board

One line per feature. A feature moves from **Todo** to **In progress** when work starts, and to **Done**
in the same commit that finishes it. That commit gets a tag, so any feature is a point to go back to:
`git switch --detach done/NAME` to look, `git revert` to take one out.

## In progress

Nothing right now.

## Todo

### Everyday editing

- [ ] **Docs where you need them.** A function's doc comment shown as formatted text: when you point at its name, and in place
  of the raw comment lines above it if you like.
- [ ] **Completion.** Names, fields and methods as you type, with their docs.

### Debugger

On Windows, Blood doesn't write the line information that ordinary debuggers need. Before the first of these starts, a
small example has to show that markers in a copy of the code, as for coverage, can stop a program and read its variables.

- [ ] **Step through code.** A Debug button beside Run and Build. Run a program or a test, stop at a breakpoint, step over, into and out, and see the call stack.
- [ ] **Conditional breakpoints.** Stop only when an expression is true, or after so many hits.
- [ ] **Variables and watches.** See what's in scope where it stopped, and keep an eye on expressions as you step.

### Speed and diagnosis

- [ ] **Profiler.** Run the program or a test and see a flame graph: press a bar to go to its code, and heat beside the lines.
  Blood samples programs by itself only on Linux and macOS, so Windows needs a way of its own.
- [ ] **Memory.** What allocates, how much, and what's still held at the end.
- [ ] **Benchmarks.** Run them, keep the results, and compare with an earlier commit.
- [ ] **Live monitor.** Processor and memory use of a running program, over time.
- [ ] **Sanitizer and replay runs.** Find races, bad memory use and undefined behavior, and replay a failing test exactly.

### Also planned

- [ ] **Vim mode.**
- [ ] **Git branches and staging part of a file.**

## Done

- [x] **Pictures in the Markdown preview.** PNG and JPEG files from the project render directly in the preview, fitted to the page.
  A missing or broken picture shows its description and why it's missing, and pictures from the web aren't loaded until you press
  **Load picture**. `done/markdown-pictures`

- [x] **Rename fields and variants.** `F2` renames a struct field or an enum variant everywhere it's used — patterns, struct literals,
  shorthands and match arms included — leaving same-named fields or variants on other types alone, checks the project right after, and
  one command takes it all back. `done/rename-fields`
- [x] **Folding.** Fold any scope away: a function, a block, a test, a type, a multi-line list or call, or a run of `//` comments.
  An arrow beside its first line, a mark where lines are hidden, hidden problems and failed tests shown on the folded line, and
  shortcuts to fold one, everything inside it, or the whole file. `done/folding`

- [x] **Usage.** Small meters in the box show how much of the plan's 5-hour and weekly limits is used, how full the conversation is, and
  what a task cost, for Claude Code, Codex and Gemini. `done/usage`
- [x] **Tool groups.** Steps between two things an agent says take one line, such as `Read 6 files, ran 2 commands`, which shows the current
  step while it works and folds out. What didn't work stays in sight. `done/tool-groups`
- [x] **Model, effort and permission mode.** Pick them in the box you write in, while an agent works or before it starts. A new task
  starts with what you used last, or with the defaults you choose in Settings. `done/agent-controls`
- [x] **A better box for writing to agents.** It's the lower part of the tab now, as wide as the tab, and no longer floats over it. Long text
  scrolls, and dragging the line above it makes room for more. `done/agent-box`
- [x] **Gemini.** Pick Gemini as the agent, beside Claude Code and Codex. It runs in Google's Antigravity CLI: Hemogen says how to install
  it, opens the sign-in, shows its plan and the subagents it starts, and sends it what you say while it works. `done/gemini`
- [x] **A new name.** Marrow is Hemogen now: the program, its wordmark, the settings folder, the plugin library and the docs. Settings,
  shortcuts, plugins and agents' work come along the first time it starts. `done/hemogen`
- [x] **Tasks across projects.** One task that covers several projects, such as a library and the program that uses it. The agent
  gets a copy of each, Hemogen checks them with each other, and you review, accept and commit it as one change. `done/across-projects`
- [x] **Tooltips.** Rest the pointer on a button, a tab, a project, a mark in the margin or a name in the code to see what it is and
  which key does the same. Names show how their definition begins, with its comment. Plugins can give theirs. `done/tooltips`
- [x] **Right-click menus and file actions.** A right press on code, a file, a tab, a definition, a problem, a test, a project, an agent
  or a panel's title offers what fits there, and plugins add to it. Files can be made, renamed, moved, copied, deleted to the
  Recycle Bin, and left out of coverage from the tree. `done/right-click`
- [x] **Rename across files.** `F2` gives a function, type, constant, method or local name another name everywhere it's used. The
  project is checked right after, and one command takes it all back. `done/rename`
- [x] **Go to definition and find usages.** `F12` or `Ctrl` and a press goes to where a name is defined, in any file, and `Shift+F12` lists
  every place that uses it. `Alt+Left` goes back. Definitions of Blood's own open to read. `done/go-to`
- [x] **Finish.** A page that sums a proposal up, a commit of only what you accepted, even when your own changes are in the same files,
  and a way back to before anything you said to the agent. `done/finish`
- [x] **Contract first.** The agent proposes signatures, access and test names, as Blood code that checks. You agree before it writes
  the rest, and Hemogen points out where the code strays from it. `done/contract`
- [x] **One glass.** Code, pages and terminals lie on the same glass as the panels, only denser. Rims, colors and shadows are drawn at
  the screen's full sharpness, and the blood is only soft light, so it looks the same on any screen. `done/one-glass`
- [x] **Drag to pick lines.** In a review, press on a line and drag over others to say what a note is about. `done/drag-lines`
- [x] **Liquid glass.** Panels of glass over drifting blood cells, which they blur, and bend at their edges. Settings says how strong
  the glass is, and whether the blood moves. Text on glass stays readable. `done/glass`
- [x] **Send now.** A message that waits for an agent can go into the turn it's working on, without stopping it. `done/send-now`
- [x] **Fix it yourself.** Edit a change in the agent's copy. The agent hears what you changed with your next message, and Hemogen
  points out when it undoes that, and can put yours back. `done/fix-it`
- [x] **New access first.** A review opens with what the change can newly reach: files, the network, other programs, and packages
  it adds or lets go further. Scripts and C code are named, since their reach can't be told. `done/new-access`
- [x] **Counterexample cards.** Hemogen tries tests on far more inputs than they do themselves. One that fails becomes a card with
  its values and a Replay button, and every later version has to get past it. `done/counterexamples`
- [x] **Check gate.** Hemogen runs the checks and tests on an agent's version itself after each round, tells what's new from what
  failed before, sends failures back to the agent, and asks before you accept one. `done/check-gate`
- [x] **Safe runs.** Tests run in an agent's copy too, in Blood's interpreter. Those that could reach the real disk, network or
  another program are left out, and nothing the agent leaves behind can pass for a result. `done/safe-runs`
- [x] **Blood tools for agents.** Every agent can look things up in Blood's guide, read definitions and who uses them, check, run
  tests that can't touch the real machine, and answer notes one by one. `hemogen --tools` works for any agent. `done/agent-tools`
- [x] **Constants together.** Constants that stand together in a file are one change in the review, to accept, reject, note or mark as
  seen at once. Each block of lines in it can still be decided by itself. `done/grouped`
- [x] **Signs of life.** What's going on moves: rings beside agents, subagents and steps, a light along the box, a bar for how
  far a plan is, and clocks that count. Settings can hold it still. Scroll bars show on every list and page. `done/animation`
- [x] **Notes.** Ask for a change or ask a question on a line, a definition or the whole change. The agent answers each one, and
  Hemogen points out what it skipped, and code it changed when you only asked. Any note can become a rule in `AGENTS.md`. `done/notes`
- [x] **Agents.** Start Claude Code, Codex or another agent on a task in one project or several, talk with it in a tab beside
  the code, answer its questions and stop it. One tree shows every agent and its subagents, and who needs you. `done/agents`
- [x] **Accept and reject.** An agent's changes by block, definition, file or all at once. Each accept is tried on a copy first,
  what you both changed waits for you to choose, and every step can be undone. `done/accept`
- [x] **Run buttons.** Run, Stop and Build at the top right, and a button beside every test, for one, a file's, or those that
  failed. `done/run-buttons`
- [x] **Several projects at once.** Several projects open in one window, each with its own files, checks, terminals and Git
  that keep going, and one list of the agents' work in all of them. `done/several-projects`
- [x] **Test coverage.** How much of each file and folder your tests run, a line down every block that ran or didn't, and a
  key that goes to the next code no test runs. `done/coverage`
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
