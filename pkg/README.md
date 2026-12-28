# Blood's window and terminal libraries, as source

These are `ui` and the packages it uses, `vt` (a terminal emulator) and `pty` (programs that run in a terminal), from Blood v0.0.25 (`pkg/` in
https://github.com/anomalyco/blood, commit 427981f, MIT license in `LICENSE`, with parts from others
named in `THIRD-PARTY-NOTICES.md`). Tests, examples and
build scripts are left out, and nothing else is changed.

They're here because of Windows. Blood refuses inline assembly in the C code of a downloaded package,
and there Windows' own headers bring some in, so the downloaded `ui` can't be built. Source in the
workspace is allowed. `vt` uses a part of `ui`, so a downloaded one would clash with the copy here.

When you update Blood, replace these folders with the ones from the same version, then take the
`test_deps`, `test_caps` and `tests` lines out of each `package.blood`. Don't edit the code here: put
what Hemogen needs in `app/`.
