# lsp

The editor's side of the [Language Server Protocol](https://microsoft.github.io/language-server-protocol/), as far as asking where a
name is defined and what it is. It makes messages and reads them. Starting the server, and carrying bytes to and from it, is up to you.

```blood
let r = lsp.Reader.new()
send(lsp.hello(0, "/code/shop"))
send(lsp.ready())
send(lsp.opened("/code/shop/lib.blood", "blood", 1, text))
// Rows and columns count from 0, and columns count bytes.
send(lsp.define(1, "/code/shop/lib.blood", 4, line, 12))
for m in r.take(bytes_from_the_server) {
    match m {
        .Place { id: _, at: .Some(p) } => show(p.path, p.line)
        .About { id: _, text } => show_markdown(text)
        // A server may ask things too, and waits for an answer.
        .Asks { id } => send(lsp.cannot(id))
        _ => {}
    }
}
```

The protocol counts columns in UTF-16. `define` and `describe` turn bytes into those, which is why they take the line's text, and
`col_in` turns a column of an answer back.
