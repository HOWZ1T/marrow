# page.md

GitHub's Markdown as a [`page`](..), with nested lists, tasks, tables, quotes and code.

```blood
let p = page.md.render("# Hi\n\nGo [here](https://example.com).")
page.relink(mut p, { _run, address => ("open", address.clone()) })
assert p[0].id == "hi"
assert p[1].spans[1].run == "open"
```

- A link's `run` is `page.md.LINK` until you change it. Addresses that could run something, such as
  `javascript:`, come out as plain text.
- Heading ids match GitHub's, so links such as `#getting-started` can find them.
- A picture comes out as a `picture` block with its description in `text` and address in `source` (empty when unsafe). HTML leaves only its words.
