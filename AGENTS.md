This is a Blood workspace (`workspace.blood`, with a `package.blood` in each member).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
Run `blood check` and `blood test` after edits (both auto-sync disk).

Hemogen is Model, View, Update, in modules:

- Each folder in `parts/` is one module: its own state, messages, `update` and view, or just data. A module never touches
  files or other programs, and names no other module than the ones in its `package.blood`. A test in
  `app/modules_tests.blood` fails when one does. Changing that split needs the owner's agreement.
- `app/` is the shell. It holds the modules' states (`App`), passes each message to the module it's for (`update`), puts
  their views together (`view.blood`), and is the only place that reads files or runs programs.
- What a module wants from outside, it says as data: its messages, or what a function returns. What it needs to show from
  elsewhere, its view takes as a parameter (`editor.Near`, `start.Around`).
- `libs/` holds the libraries that are also in Blood Bank. Change them in both.

Then:

- Everything a user can press runs a command by name through `App.act` (`app/run.blood`). Add features there, not in a view.
- A tooltip (`parts/look/tips.blood`) starts where the thing is drawn: `look.tip` for a node of its own, `Tips.hear` for one of many
  painted in a node. The module says only what it is and which command it runs. `app/tips.blood` adds the key and the words.
- What a right press offers (`app/context.blood`) is a list of commands with an `arg` for what was pressed. A module says where the press was
  and no more. Something that can't be undone goes through `Prompt.sure`.
- Menus and the palette (`app/offers.blood`) only list commands by name. Everything that scrolls uses `look.Scroller`.
- Several projects can be open (`app/desks.blood`). What belongs to one is in its `Desk`, and `App.desk` is the one at hand.
  Code for one project uses `a.desk` and never asks which one it is. To act on another, `enter` it and `enter` back. Opening,
  showing and closing projects waits in `App.later` until no project is in the middle of something.
- What a name means is found in steps (`app/seek.blood`): each asks `blood lsp` or `blood show` something, and `Crew.ask_around`
  (`app/guide.blood`) brings the answer between frames. `naming.read` finds the names in code, and only the server or
  `--callers` may say that two are the same. The server doesn't know fields and variants, so those go by name and say so.
- Panels are rows of data (`parts/panels`). There's one renderer for all of them.
- A new message or field for plugins goes in `libs/hemogen_plugin/wire.blood` and `PLUGINS.md` together.
- `plugins/review` never runs or trusts anything in a proposal's copy: not its Git repository, hooks or settings. It reads
  files, follows no links, and compares with Hemogen's own `base`. With a copy open as the project (`App.is_copy`), programs and the
  Git plugin stay off. Its tests run with `--engine vm`, where `blood` turns away any that could reach the real machine, and
  `--db` keeps `blood`'s files out of the copy (`App.safe_store`), or the agent could plant results there.
- Every decision in `plugins/review` is a `Plan` first, worked out in full and tried in a copy, and `carry_out` is the only
  code that writes to the user's files. `take.blood` moves pieces between texts and touches no disk.
- `bundle.blood` joins constants that stand together into one piece to look at. `State.pieces` are what's shown, and `State.raw` what's
  there: `expand` turns what's picked into raw pieces before anything is planned.
- The user's own edits in a copy (`fixes.blood`) are told from the agent's by Hemogen's `saved` event alone. The review plugin is the
  only one that writes `fixes.json`. The agents plugin reads it, and says `review.fixes-told` once it has passed them on.
- A contract (`plugins/review/contract.blood`) compares what definitions look like from outside, by `head_of`, never their bodies.
  Its stage decides what the review page offers: nothing can be accepted while it's `asked`.
- A commit of what was accepted (`plugins/review/finish.blood`) is worked out from the steps in `undo/`, on top of the last commit, and
  uses `own_git`, which runs the user's hooks. Everything else in the review plugin uses `git`, which never does.
- A proposal can be for several projects (`plugins/review/several.blood`). A path there starts at the folder with the copies, and only
  `Proposal.yours` and `place_of` turn it into a project's own. `tied.blood` makes them one workspace to check together, in a folder that
  neither you nor the agent works in.
- The gate (`plugins/review/gate.blood`) is a `Trip`: it says which command comes next and takes in what it printed, and
  `State.go_on` runs them one at a time without waiting. The agents plugin reports `review.turn` when an agent begins and ends.
  A name `blood` doesn't know is a refusal too, so only failures that ran count as old ones.
- A note's place is a `Spot`: a piece, its lines and the code on them, so that it's found again after the code moves. Notes reach
  the agent as text that starts with the round's number (`Notes.send`), and `answers` reads the replies. The review plugin runs
  `agents.tell`, and the agents plugin answers with `review.heard` when the turn is over, however it ended.
- `plugins/coverage` never touches the project, except for `hemogen.json`. It marks a copy in Hemogen's own folder. Markers
  never add a line, so a line in the copy is the same line in the project. When Hemogen starts with `HEMOGEN_CC` set, it's
  acting as `blood`'s C compiler, and has to pass on everything it isn't there to change.
- `plugins/agents` never waits for an agent. The shell runs the agent's program and passes on its lines (`Crew.listen`),
  `Agent.hear` says what they mean, and answers collect in `Agent.out`. `live.blood` reads and writes nothing, so its tests
  are a conversation in text. An agent only ever works in a proposal's copy.
- A setting of an agent has a role (`role_of`): model, effort, mode, or none. `choices.json` keeps what each agent offers, what was picked last
  and what's fixed, and is read anew each time, since every open project has its own plugin process. The one called `probe` is
  an agent that's only asked what it offers: it never gets a task, a project or tools.
- Usage (`plugins/agents/usage.blood`) is only ever what an agent says. Don't count or guess any of it.
- Steps go into groups in `groups.blood`, when the page is drawn. The record keeps every step as it came.
- `plugins/tools` is `hemogen --tools`, which an agent starts for itself. It runs outside the agent's sandbox, so a tool may only
  look: nothing in it writes to a project, and tests run with `--engine vm`, where `blood` turns away any that could reach the
  real machine. Pass names to `blood` only after `fits`. An answer to a note goes through the `answers` folder, since only the
  review plugin writes `notes.json`.
- `plugins/git`, `plugins/markdown`, `plugins/coverage`, `plugins/agents` and `plugins/review` may use `libs/` and nothing from `app/` or `parts/`.
  `plugins/agents` also uses `plugins/review`, to make copies, and `plugins/tools` does for notes.
- `BOARD.md` lists the features. Move a feature to **In progress** when you start it. Finish it with one commit
  that also moves it to **Done**, and tag that commit `done/NAME`.
- `ui` skips a node's content when it looks for who hears an input. Work out what an `on_input` handler needs
  before the node opens, never inside it.
- `ui` drops what a node paints after a node inside it. Paint first, scroll bars too, and open the nodes last.
- What moves while something goes on is in `parts/look/moving.blood`. It drifts by itself, without a redraw, and holds still
  when `Palette.still` says so. Don't move anything any other way.
- The window's glass is painted here, since `ui` can't blur or bend what's behind a node on Windows. `parts/glass` simulates the cells
  and paints two small pictures: the blood itself, and its light through the panes. `app/backdrop.blood` hands them to the window as
  images. They get stretched a lot on a large screen, so keep everything in them soft. Whatever has to be sharp (a sheet's color,
  rim and shadow) is drawn by the window in `parts/look/pane.blood`. Look at any change at 2560 by 1440 too.
- Every surface is a `look.Sheet`: `Panel`, `Code` (denser, also for pages and terminals), `Popup`, `Field` and `Rail`. Draw what lies
  on one with `Palette.on_sheet`, and give containers `p.ground()` or `p.paper()` as a background. What opens over the rest also
  needs its place in `panes` (`app/view.blood`).
- Text on glass is moved to a readable shade from the brightest and darkest the light can get (`Paints.range`), so a change to the
  blood's colors or to the blur has to keep the tests in `parts/glass` passing.
- Pixel loops in `parts/glass/paint.blood` run 30 times a second. Measure before and after a change to them.
- The start screen (`parts/start`, `app/home.blood`) has no project behind it: `a.project.root` is empty until one opens.
- A new symbol goes in `parts/look/icons.blood` and in the list in `PLUGINS.md`.
- `pkg/` is Blood's own code, copied in so that Windows can build it. Don't edit it. `blood test hemogen` and `blood lint hemogen` skip it.
- Red is the brand and orange is an error, never the other way around (`brand/README.md`). `parts/look/logo_shapes.blood` is generated by `brand/shapes.py`.
