# textbuf

A text editor's engine, without the editor: no window, no files, no services.

```blood
let b = textbuf.Buffer.from_text("one\ntwo")
b.toggle_caret(textbuf.Pos { line: 1, col: 0 })
b.insert("> ", true)
assert b.to_text() == "> one\n> two"
assert b.undo_step()
assert b.to_text() == "one\ntwo"
```

- Columns are byte offsets into a line, and always sit at the start of a character.
- Every edit works at all the cursors and undoes as one step. Typing groups into one step too.
- `rev` changes with every edit and goes back on undo, so `is_dirty` is right after undoing to the saved text.
- `dirty_from` is the first line that changed. A highlighter can start there, then clear it.
- Line endings survive: a file that came with CRLF goes back out with it.
