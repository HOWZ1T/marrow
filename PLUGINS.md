# Changing and extending Hemogen

Two things live in one folder: `settings.json` and a `plugins` folder. `hemogen --config` prints where
that is. On Windows it's `%APPDATA%\hemogen`; elsewhere it's `~/.config/hemogen`.

## Settings

Press Ctrl+, for the settings page, which covers the theme, code size, where panels go and which
plugins run. **Edit settings.json** at the bottom opens the file itself, for keys and colors too. Saving
it applies it.

```json
{
    "theme": "system",
    "font_size": 14,
    "layout": {
        "left": ["files"],
        "left-bottom": ["definitions"],
        "right": ["git"],
        "bottom": ["problems", "tests"],
        "hidden": []
    },
    "keys": { "ctrl+g": "show.git", "f5": "" },
    "colors": { "accent": "#e08e5a" },
    "off": ["todos"]
}
```

- **`theme`** is `system`, `light`, `dark`, or the name of a theme that a plugin brings.
- **`layout`** puts panels in slots, in order. Several in one slot become tabs. A panel you don't list
  goes where it asks to.
- **`keys`** runs any command by name. An empty name frees the key. Your keys come first, then Hemogen's,
  then plugins'.
- **`colors`** replaces the theme's: `code`, `side`, `raised`, `line`, `text`, `muted`, `faint`,
  `accent`, `select`, `current`, `hover`, `match`, `good`, `bad`, `warn`, `keyword`, `string`,
  `number`, `kind`, `call` and `comment`. `rail` is behind the start screen's menu, and `field` behind the
  status bar.
- **`shell`** is the program for new terminals, with any arguments, such as `pwsh.exe -NoLogo`.
- **`off`** leaves plugins off, by name. Even `git`.

`autosave` is `true` unless you change it. `glass` is how strong the window's glass is, from 0 for none to 100, and `flow`
is whether the blood behind it moves. `keys` holds the Default profile's changes. Named profiles are in
`profiles`, and `profile` says which one is in use. File, Shortcuts changes all of these for you.

## Plugins

A plugin is a program that Hemogen starts and talks to in lines of JSON. It can be written in any
language. It runs apart from the editor, so if it's slow or crashes, Hemogen carries on without it.
**Show Plugins** in the command palette lists them, with buttons to stop and restart each one.

> A plugin is an ordinary program with all of your access: your files, your network, everything. Only
> install one you trust. Hemogen never runs plugins from a project you open, only from your own folder.

Give each one a folder under `plugins`, with a `plugin.json`:

```json
{ "name": "todos", "run": ["todos.exe"] }
```

`run` is the program and its arguments. A program inside the plugin's folder is found first, then your
`PATH`. It starts in the open project's folder.

### A theme needs no program

```json
{
    "name": "rust-belt",
    "themes": [
        { "name": "Rust belt", "light": false, "colors": { "accent": "#e08e5a", "code": "#1d1815" } }
    ]
}
```

Colors you leave out come from Hemogen's own light or dark theme.

### Writing one in Blood

`examples/todos` is a whole plugin in about 70 lines. This one greets you:

```blood
namespace hello

pub fn main() needs { std.sys.Stdio } {
    let port = hemogen.plugin.Port.new()
    while port.next() is .Some(e) {
        if e.on == "start" { hemogen.plugin.send(hemogen.plugin.Act { verb: "command", id: "hello.greet", title: "Say hello", keys: "Ctrl+H" }) }
        if e.on == "run" { hemogen.plugin.send(hemogen.plugin.Act { verb: "note", text: "Hello from ${e.path}" }) }
    }
}
```

To install the sample on Windows, from this folder:

```powershell
$to = "$env:APPDATA\hemogen\plugins\todos"
mkdir $to
blood build todos.main -o "$to\todos.exe"
copy examples\todos\plugin.json $to
```

Then run **Reload settings and plugins** from the palette.

### Writing one in anything else

Read a line, act on it, write lines back, and flush after each. Stop when the input ends. In Python:

```python
import sys, json
for line in sys.stdin:
    event = json.loads(line)
    if event["on"] == "saved":
        print(json.dumps({"do": "note", "text": "Saved " + event["path"]}), flush=True)
```

## What Hemogen tells a plugin

| `on` | When | Fields |
|---|---|---|
| `start` | first, once | `root`, `home` (a folder the plugin can keep things in), `version`, `path` of the open file |
| `opened`, `saved`, `closed` | to a file | `path` |
| `active` | another file came to the front | `path` |
| `focus` | the window came back to the front | |
| `tested` | a test run finished | `arg` is `asked` when the user started it, and empty after a save |
| `tick` | about every two seconds, or every second, if the plugin sent `tick` | |
| `changed` | the open file was edited, once typing pauses, if the plugin sent `watch` | `path`, `text` |
| `run` | someone used a command, row, button or field | `run`, `arg`, the open file's `path`, `line`, `col` and selected `text`, in `unsaved` the open files with work that isn't on disk yet, and in `projects` the folder of every open project |
| `said` | a program the plugin started wrote whole lines | `id`, and the lines in `text` |
| `ended` | that program is gone, or couldn't start | `id`, and its last words in `text` |

## What a plugin can ask for

| `do` | Does | Fields |
|---|---|---|
| `panel` | adds or replaces a panel | `id`, `title`, `slot`, `rows`, `buttons`, `field`, `badge`, `tone`, and `text` to show when it's empty |
| `command` | adds a command | `id`, `title`, `keys`, `menu`, and `offer` for the places where a right-click shows it. See below |
| `work` | lists what's going on, such as agents at work, in the **Agents** panel of every open project. Pressing a row goes to this project first | `id`, `rows`. See below |
| `status` | sets an item in the status bar, or removes it when `text` is empty | `id`, `text`, `tone`, `run`, `tip` |
| `marks` | replaces this plugin's marks on one file | `path`, `marks` |
| `paths` | replaces this plugin's colors on file names | `marks` |
| `open` | opens a file | `path`, `line`, `col` |
| `show` | opens a read-only tab | `id`, `title`, `text`, `lang`, `field` for a box to type in below a page, `live` for a ring in its tab while something goes on, and `at`: the `id` of a block to scroll to, or `@end` to stay at the end as the page grows |
| `view` | shows a page in an open file's own tab, in place of its code. Without `blocks`, the code comes back | `path`, `blocks` |
| `tools` | puts buttons at the right end of the tab bar while a file is in front | `path`, or the `id` of a `show`, and `buttons` |
| `refresh` | the same as `show`, but only for a tab that's still open, and leaves the front tab alone | |
| `close` | closes a tab that `show` opened | `id` |
| `remove` | takes one of this plugin's panels away | `id` |
| `edit` | changes an open file, as one undo step | `path`, `line`, `col`, `end_line`, `end_col`, `text` |
| `clear` | empties the field of a panel or a tab | `id` |
| `reload` | reads open files and the tree from disk again, after the plugin changed files | `arg`: `check` runs the checks and tests too. `args`: the folders of all projects it's about, when that's more than this one |
| `note` | says something in the status bar | `text` |
| `run` | runs any command | `run`, `arg` |
| `program` | starts a program that works with the plugin, such as a language server. It ends with the plugin | `id`, the program and its arguments in `args`, and in `path` the folder it runs in |
| `send` | writes a line to that program | `id`, `text` |
| `stop` | ends that program | `id` |
| `watch` | asks for `changed` | |
| `tick` | asks for `tick`, to look for changes that nobody announces | `arg`: `1` for one every second, such as to count time |

Paths are full, with `/` between folders. Lines and columns count from 1, and columns count bytes, as
`blood` does.

- **A row** has `text`, `detail`, `icon`, `mark` (a letter or two), `dot` and `tone` for color,
  `indent`, `open` for an arrow, `run` and `arg` for a click, `buttons`, and `menu`: more buttons, for a right-click. With `live: true` its dot moves: a `call` dot becomes a
  ring that turns, and any other calls for attention. With `heading: true` and an `id` it
  starts a group that folds.
- **An icon** is a small symbol before the text: `struct`, `enum`, `type`, `trait`, `impl`, `service`,
  `layer`, `const`, `fn`, `test`, `check`, `cross`, `folder`, `plus`, `sliders`, `back`, `pencil`, `split`, `eye`,
  `play`, `stop`, `prompt`, `search`, `globe`, `dots`, `branch` or `ask`.
- **A button** has `label`, `run`, `arg`, and `confirm`: a warning to show first, so that only a second
  press goes ahead.
- **`menu`** puts a command in the menu bar: `File`, `Edit`, `View`, `Go`, `Run`, `Terminal`, `Help`, or a menu of your own. In a
  menu of your own, `Git: Commit` shows as `Commit`.
- **A `tip`** is what a tooltip says when the pointer rests on a row, a button, a mark, a status item or a link on a page. A button
  without one shows its command's title and key, or its own label when it only has an icon.
- **`offer`** puts a command in right-click menus, for any of `code`, `file`, `folder`, `tab`, `definition`, `test`, `problem` and
  `project`. Its `arg` is then what was pressed: the full path, the full name of the definition or test, or the problem's text.
  With `lang`, it's only for files that end in that, such as `md`. For what's listed in `args` it's called `text` instead of its
  title, such as `Count again`. Send the command again to change that list.
- **A button** can have an `icon` in place of its label, and `on` when it's the choice in use.
- **A field** has `hint` and `run`. Enter sends what's typed as `arg`. In a tab it's a box that grows with its text:
  Shift+Enter starts a new line, `label` names its button, `buttons` adds others, `text` is what it starts out with, and
  `cancel` is what Escape runs. `tools` are quieter buttons at its bottom left, and one with `choices` opens them as a menu: each has a
  `label`, a `tip` beside it, `run` and `arg`, and `on` for the one in use. `meters` have a `label`, a `share` from 0 to 1, a `tone` and
  a `tip`. With `busy: true` a light runs along its edge. While `run` stays the same, what's typed stays too.
- **Work** is a list of rows. One without an `indent` is a piece of work: a `call` dot says it's going on, and a `warn` or
  `bad` dot that it waits for the user, which the number on the project counts. Rows with an `indent` belong to the one above.
  When two plugins list a piece with the same `id`, it's one row: the first plugin's, with what waits in the other added once
  the first is done.
- **A mark** has `line`, `end`, `tone` and `text`. With `text` it's a note after the code. Without, it's
  a bar beside the line number, or with `outer` in the next column, where test results are. With `shade` it shades the
  code, from `col` on the first line to just before `end_col` on the last.
- **A slot** is `left`, `left-bottom`, `right` or `bottom`.
- **A tone** is `muted`, `faint`, `accent`, `good`, `bad`, `warn`, `keyword`, `string`, `number`,
  `kind` or `call`.

`libs/hemogen_plugin/wire.blood` is the full definition.

## Pages

`panel`, `show` and `refresh` also take `blocks`: formatted text in place of rows or code. The Markdown
preview is made this way, and so can any page of your own.

| `kind` | Shows | Fields |
|---|---|---|
| `text` | a paragraph | `spans`, `indent` |
| `heading` | a heading | `spans`, `level` from 1 to 6, `id` for links to it, `mark` for a symbol before it, and `buttons` at its right end |
| `item` | a list item | `spans`, `indent`, `mark`: `-`, a number such as `1.`, `[ ]` or `[x]` |
| `code` | highlighted code, with a button that copies it | `text`, `lang`, `indent` |
| `table` | a table | `rows` of `cells` of `spans`, the first being its header, and `align`: `l`, `c` or `r` for each column |
| `rule` | a line across | |
| `diff` | two versions of some code | `lines`, `lang`, and `split` for side by side where there's room |
| `actions` | a row of buttons | `buttons`: spans with a `run`, the main one `bold` |
| `said` | something a person said, set apart | `spans` |
| `note` | a remark beside the code, and what was said back | `spans`, `tone` for the line down its side, `buttons`, `id`, `live` while it waits for something |
| `step` | one thing that was done, in a line | `spans`, `mark` for a symbol, `tone` for its color, `run` and `arg` for a press on it, `open` for an arrow, `live` while it goes on |
| `share` | how far something is, as a bar | `share` from 0 to 1, `indent` |
| `columns` | side-by-side columns of cards, such as a Kanban board | `columns`, each with `title`, `badge`, `tone`, `empty`, `buttons`, and `cards` (`title`, `spans`, `tone`, `badge`, `run`, `arg`, `tip`, `buttons`) |
| `picture` | a picture | `source` (project file path or web address), `text` for its description, `indent`, and optional `run` and `arg` when pressed |

A line of a `diff` has `side` (`cut`, `add`, `gap` for lines left out, or none for a line on both sides), `old` and `new` for
its numbers, `text`, and `marks`: pairs of bytes to highlight. A `gap` can have a `run` and an `arg`, and so can a line. Lines
with the same `drag` can be picked together by dragging: `run` then gets the first line's `arg`, a line break and the last one's.

Every block can also have a `quote`: how many quotes it's inside. A span is `text` with `bold`, `italic`,
`code` or `strike`. With `run` and `arg` it's a link that runs a command:

```json
{"do": "panel", "id": "hello", "title": "Hello", "slot": "right", "blocks": [
  {"kind": "heading", "level": 1, "spans": [{"text": "Hello"}]},
  {"kind": "text", "spans": [{"text": "See the "}, {"text": "website", "run": "app.browse", "arg": "https://example.com"}]}
]}
```

`app.browse` opens a web page, `window.open` opens a folder in another Hemogen window, `go.file` opens a file, `clip.copy` copies `arg`, and `page.go` scrolls to
the heading with that `id`.

## Commands

Any of these work in `keys`, in a row or button, and in a plugin's `run`. The ones with an argument need
one, so they don't suit keys.

- **Files:** `file.save`, `file.close`, `file.reload`, `files.toggle` (folder), `files.new` (folder), `files.folder` (folder),
  `files.rename` (path), `files.delete` (path), `files.cut` (path), `files.copy` (path), `files.paste` (folder), `files.reveal`
  (path, in the tree), `files.show` (path, in the system's file manager)
- **Find:** `find.file`, `find.command`, `find.definition`, `find.text`, `find.next`, `find.previous`
- **Go:** `go.definition`, `go.usages`, `go.back`, `go.forward`, `go.problem`, `go.file` (path), `go.line` (line), `go.place` (`file:line:col`), `go.test` (name)
- **Edit:** `edit.undo`, `edit.redo`, `edit.cut`, `edit.copy`, `edit.paste`, `edit.rename`, `edit.rename-undo`, `edit.comment`,
  `edit.line-up`, `edit.line-down`, `edit.select-line`, `edit.select-all`, `edit.next-match`,
  `edit.cursor-above`, `edit.cursor-below`
- **Fold:** `fold.here`, `fold.inside`, `fold.all`
- **View:** `view.side`, `view.bottom`, `view.theme`, `view.light`, `view.system`, `view.glass`, `view.flow`,
  `view.next-tab`, `view.previous-tab`, `theme.use` (name), `show.` and a panel's id, `panel.type` (panel)
- **Projects:** `project.recent`, `project.new`, `project.browse`, `project.open` (path),
  `project.forget` (path)
- **Settings:** `settings.show`, `settings.open` (the file), `settings.set` with one of `theme=dark`,
  `font_size=15`, `glass=60`, `flow=off`, `panel.git=right` or `plugin.todos=off`
- **Terminal:** `terminal.show`, `terminal.new`, `terminal.next`, `terminal.close`, `terminal.open` (folder), `terminal.run`
  (a command to type in a new one)
- **The rest:** `check.run`, `picture.load` (web address), `plugins.reload`, `plugins.start` (name),
  `plugins.stop` (name), `app.quit`
- **Git:** `git.commit`, `git.stage-all`, `git.stage-file`, `git.diff-file`, `git.pull`, `git.push`,
  `git.fetch`, `git.refresh`, `git.init`
