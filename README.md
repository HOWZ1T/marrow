# Hemogen

An IDE for Blood, written in Blood. It draws its own window on the GPU with Blood's `ui` library.

## Run it

You need Blood 0.0.25 on your `PATH`, and a C compiler for it to link with:

- **Windows 10 or 11:** Clang 16 or newer, `lld-link`, and the Visual Studio C++ Build Tools with a
  Windows SDK.
- **Linux:** Clang 16 or newer and `lld`.
- **A Mac with Apple silicon:** the Xcode Command Line Tools.

Then, in this folder:

```sh
blood pkg fetch                         # the first time, and after an update that needs a new package
blood build hemogen.main -o hemogen.exe    # leave off .exe outside Windows
```

It starts on your projects. To skip that, give it a folder: `hemogen path/to/project`.

## What it does

- **Glass.** The whole window is glass, and blood cells drift by behind it. Panels and menus blur them, and bend them at their
  edges. Code, pages and terminals lie on a denser sheet that lets only a slow glow through. **Settings** has a slider for how strong the glass is, all the way
  down to none, and a switch for whether the blood moves. It rests while you're in another window, and when the system asks for less
  animation. If the system asks for solid windows, there's no glass until you turn it on.
- **A start screen** with your recent projects, a form for a new one, and settings. Type to search the
  list, or type a folder's path to open it.
- **Right-click** almost anything for what fits there: code, files, tabs, definitions, problems, tests, projects, agents and panel
  titles. `Shift+F10` does it at the cursor. Plugins add their own.
- **Tooltips** say what's under the pointer once it rests: what a button does and its key, what a mark in the margin means, and for
  a name in the code how its definition begins and the comment above it. `Ctrl+I` shows that for the name at the cursor. Settings
  can turn them off.
- **Files** on the left, with the open file's **definitions** below them, grouped by type. Each type has
  its own symbol, and a test's symbol shows how it last went. Right-click a file or a folder to make, rename, cut, copy, paste or
  delete. Open tabs follow a file that moves, and what you delete goes to the Recycle Bin.
- **Code** in the middle: highlighting, folding, several cursors, undo, find, comment, move lines.
- **Follow names.** `F12`, or `Ctrl` and a press, goes from a name to its definition, in any file, and `Alt+Left` goes back.
  `Shift+F12` lists every place that uses it. A definition of Blood's own opens to read. `F2` gives a name — including struct
  fields and enum variants — another name in every file that uses it, leaves same-named members on other types alone, checks the
  project right after, and can take it all back.
- **Checks on save.** `blood check` runs in the background, then `blood test`. Errors show beside the
  line, and each test gets a green or orange mark.
- **Git**: changes, diffs, staging, commits, pull and push, with bars beside changed lines.
- **Markdown.** Three buttons at the top right of a Markdown file switch between editing, editing beside a
  preview that follows as you type, and the preview alone. `Ctrl+Shift+V` shows and hides the preview. Links, tables, task lists, highlighted code and PNG and JPEG pictures from the project work, fitted to the page. A missing or broken picture shows its description and why, and pictures from the web stay unloaded until you press **Load picture**.
- **Agents.** `Ctrl+Shift+A` or **New agent** in the **Agents** panel: write the task, pick Claude Code, Codex, Gemini or another
  agent, and the projects it may work in. It works in a copy, in a tab beside your code where you see what it does, reply,
  answer its questions and stop it. The box you write in has its model, effort and permission mode, and shows how much of your plan is used. The **Agents** panel shows every agent and its subagents in all open projects, what each is
  doing and for how long. Whatever is going on moves: a ring turns beside it, a light runs along the box, and a bar shows how
  far the plan is. **Settings** can hold all that still, and it is still when the system asks for less animation. Press an agent to read along. The number on a project counts what waits for you there. Setting it
  up, and adding agents of your own, is in [docs/agents.md](docs/agents.md).
- **Blood tools for agents.** Agents get tools to look things up in Blood's guide, read definitions and who uses them, check the
  project, run its tests safely, and answer your notes. `hemogen --tools` gives them to any agent that speaks MCP.
- **Review an agent's changes.** Your files don't change until you accept. To work with an agent Hemogen doesn't run, say what
  should change in the **Review** panel, and **Terminal there** opens a terminal in the copy it makes.
  **Review** shows what the agent did, by definition, side by side or inline, with constants that stand together as one change, and who uses what it changed. Mark what
  you've seen, and next time look at only what's new. **Open the copy** opens it as a project of its own. Its tests run in Blood's
  interpreter, without those that could reach the real disk, network or another program. Its programs and Git stay off, since
  the agent may have changed those.
- **Accept or reject.** Decide on one block, a definition, a file or everything. Hemogen first tries an accept on a copy of
  your project: if a change needs another one to compile, it offers both. Your own edits to the same file stay, and where you
  both changed the same lines it shows the two and you choose. **Undo the last one** takes back one step after another.
- **Contract first.** Pick it for a new agent, and it proposes signatures, types, access and test names before any code. They're real
  Blood with empty bodies, so they have to check. Once you agree, the review shows what's still to be written and points out whatever
  isn't as agreed.
- **Finish.** Commit only what you accepted, even when your own changes are in the same files, and go back to how the agent's
  copy was before anything you said.
- **New access first.** A review opens with what the change can newly reach: files, the network, other programs, or a package that
  may. Press one to see its code.
- **Checks you can trust.** When an agent is done, Hemogen runs the checks and tests on its version itself, shows what fails on what
  input, and can send that back to the agent. It tries tests on many more inputs than they do themselves, and keeps the ones that
  fail to try again on every later version. Accepting a version that fails asks first.
- **Fix it yourself.** **Edit** beside a change opens it in the agent's copy. The agent is told what you changed, and Hemogen points
  out when it undoes that.
- **Notes.** Press a line of a change, drag over several, or press **Note** beside a name, to ask for a change or ask a question. Press a second line to
  cover what's between. Notes go to the agent together, or one at once with **Send now**, and each comes back as fixed, explained or
  disagreed, or shows that it wasn't answered. Reply or close it. **Make it a rule** adds it to the project's `AGENTS.md`. How review
  all works is in [docs/agent-review.md](docs/agent-review.md).
- **Run, build and test.** **Run** and **Build** at the top right start the project's program in a terminal of its own, where
  you can type to it, and **Stop** ends it. With several programs, Hemogen asks once which one you mean. The triangle beside a
  test runs that test, the double one at the top of a file runs all of its tests, and the one beside `main` runs the program.
  The **Tests** panel can run one again, or only those that failed.
- **Several projects at once.** Opening a project adds it to the ones that are open. The strip on the left shows
  each with a dot for how its checks stand and a number for how much waits for you there. **+** adds another. Press one, or
  `Alt+1` to `Alt+9`, to go to it. The others keep their files, terminals, checks, agents and plugins going.
  `Ctrl+Shift+W` closes a project.
  `hemogen A B` opens several folders together.
- **One task in several projects.** An agent can change a library and the program that uses it together. You review, accept and commit
  that as one change, and Hemogen checks the two with each other.
- **Test coverage.** `Shift+F5` runs the tests and shows how much of each file and folder they run, in the **Coverage**
  panel. `F5` measures too, after its own test run. Open a file there to see the code no test runs, or press `Shift+F8` to go from one piece to the
  next. In the code, a green line runs down every block that ran, an amber one down what didn't, and the exact part that
  never ran is shaded. Tests aren't counted. **Leave out** drops a folder, and `hemogen.json` in the project remembers that. The panel
  is on the left. **Settings** can move it, like any panel.
- **Terminals** in the bottom panel. Ctrl and the backtick key opens one in the project's folder, and full-screen programs work. Hold Ctrl and
  press a web address, or a place such as `src/main.blood:4:10`, to open it. Ctrl with a letter goes to the program, so use
  `Ctrl+Shift+P` or a menu for Hemogen's own commands. Hemogen starts PowerShell on Windows and your own shell elsewhere: set
  `"shell"` in `settings.json` to use another.
- **Autosave.** Files save by themselves a second after typing pauses, or when you switch away. Hemogen never writes
  over a file that something else changed. Turn it off in Settings.
- **Your own shortcuts.** File, Shortcuts lists every command. Change its keys there, and keep sets of them as
  profiles.
- **Plugins.** Panels, commands, keys, colors and layout are all open to change. Git and the Markdown
  preview are plugins themselves. See [PLUGINS.md](PLUGINS.md).

## Keys

| Keys | Does |
|---|---|
| Ctrl+P, Ctrl+Shift+P, Ctrl+Shift+O | Go to a file, a command, a definition in this file |
| Ctrl+S, F5 | Save and check now, check without saving |
| F8 | Go to the next problem |
| F12, Shift+F12 | Go to the definition of the name at the cursor, or find its usages |
| Ctrl+N | New file |
| Ctrl+I | Say what's at the cursor |
| Shift+F10 | Show what fits at the cursor, as a right-click does |
| F2 | Rename what's at the cursor, everywhere |
| Alt+Left, Alt+Right | Go back, or forward again |
| Alt+F, Alt+E and so on | Open a menu |
| Shift and the wheel | Scroll sideways |
| Middle button | Scroll the way the pointer moves: hold and move, or click, move and click again |
| Ctrl+Shift+V | Show or hide the Markdown preview |
| Ctrl+F5, Ctrl+Shift+F5 | Run the program, stop it |
| Ctrl+Shift+B | Build the program |
| Ctrl+Shift+T | Run the test at the cursor |
| Alt+1 to Alt+9 | Go to an open project |
| Ctrl+Shift+W | Close this project |
| Ctrl+Shift+A, Ctrl+Alt+A | Start an agent, go to one that needs you |
| Enter, Shift+Enter | Send what you typed to an agent, start a new line |
| Shift+F5 | Run the tests and measure coverage |
| Shift+F8 | Go to the next code no test runs |
| Ctrl+Shift+K, Ctrl+Shift+D | Commit, show changes to this file |
| Ctrl+D, Ctrl+Alt+Up or Down, Alt+click | Add a cursor |
| Ctrl+` and Ctrl+Shift+` | Show or hide the terminal, open another |
| Ctrl+Shift+C, Ctrl+Shift+V | Copy and paste in a terminal. Ctrl+C copies too while something is selected |
| Ctrl+F, then Enter, F3 or Shift+F3 | Find, next, previous |
| Ctrl+Shift+[, Ctrl+Shift+], Ctrl+Shift+\ | Fold or unfold here, here and inside, or all |
| Ctrl+/, Alt+Up or Down | Comment lines, move lines |
| Ctrl+B, Ctrl+J | Show or hide the sidebar, the bottom panel |
| Ctrl+R, Ctrl+O, Ctrl+Shift+N | Open a recent project, open a folder, make a project |
| Ctrl+, | Settings |

On a Mac, use Cmd for Ctrl.

## Not there yet

Completion, find references and Vim mode. Git can't switch or create branches
yet, or stage part of a file. Screen
readers can't read the code yet, and composing text with an input method shows nothing until it's
committed.

## Where things are

| Folder | Holds |
|---|---|
| `app/` | The shell: it holds the state, passes messages around, and does everything with files and programs |
| `parts/` | The modules, each with its own state, messages and view: `editor`, `panels`, `start`, `terminal`, `commands`, `project`, `naming` for the names in code, and `look` for the drawing they share |
| `libs/` | Libraries that don't need Hemogen, also in [Blood Bank](https://github.com/HOWZ1T/bloodbank). `hemogen_plugin` is what plugins are written with |
| `plugins/markdown/` | The Markdown preview. Built in and run the same way as Git |
| `plugins/coverage/` | Test coverage: a marked copy of the project, a stand-in for the C compiler, and the panel |
| `plugins/agents/` | Agents: their conversations, their subagents, and the form that starts one. `libs/acp` speaks their protocol |
| `plugins/review/` | Proposals: copies for agents to work in, and what changed in them |
| `plugins/git/` | The Git plugin. It's built into the program, and runs as a process of its own |
| `examples/todos/` | A sample plugin to copy |
| `pkg/` | Blood's window and terminal libraries as source. [Why it's here](pkg/README.md) |
| `brand/` | The logo, its colors, and the script that draws it |
