# page

Formatted text as data. A page is a `Vec<page.Block>`: headings, paragraphs, list items, code, tables, rules, pictures, diffs with
marks and buttons, steps, notes and progress bars.
What makes a page and what shows it needn't know each other, and the types turn into JSON, so they can be
separate programs.

```blood
let p: Vec<page.Block> = [
    page.Block { kind: "heading", level: 1, spans: [page.Span { text: "Hello" }] }
    page.Block { kind: "text", spans: [page.Span { text: "See the " }, page.Span { text: "site", run: "link", arg: "https://example.com" }] }
]
let json = std.json.encode(p[1])
assert page.plain(p[1].spans) == "See the site"
```

`page.relink` changes every link at once. [`page.md`](md) makes pages from Markdown.
