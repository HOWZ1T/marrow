# outline

The definitions in a Blood file, read straight from its text. It doesn't ask the compiler, so it's quick enough
to run on every keystroke and works while the file has mistakes in it.

```blood
let defs = outline.read(["pub fn hi() {", "}", "struct S {}"])
assert defs[0].name == "hi" && defs[0].public
assert defs[1].kind == .Struct && defs[1].line == 2
```

It relies on declarations starting at the margin.
`outline.def_at(defs, line)` finds the definition a line belongs to.
