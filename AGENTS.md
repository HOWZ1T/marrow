This is a Blood workspace (`workspace.blood`, with a `package.blood` in each member).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
Run `blood check` and `blood test` after edits (both auto-sync disk).

- Everything a user can press runs a command by name through `App.act`. Add features there, not in `view.blood`.
- Panels are rows of data (`app/panel.blood`). There's one renderer for all of them.
- A new message or field for plugins goes in `plugin/wire.blood` and `PLUGINS.md` together.
- `plugins/git` may use `marrow.plugin` and nothing from `app/`.
- The start screen (`app/home.blood`, `app/home_view.blood`) has no project behind it: `a.root` is empty until one opens.
- A new symbol goes in `app/icons.blood` and in the list in `PLUGINS.md`.
- `pkg/` is Blood's own code, copied in so that Windows can build it. Don't edit it. `blood test marrow` and `blood lint marrow` skip it.
