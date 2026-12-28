# mirror

Keep a second copy of a project's folder up to date, to try something there without touching the first.

```blood
mirror.sync("/work/app", "/tmp/app-copy", Set.new())?
```

Only what changed is copied again, so a tool that works in the copy keeps most of what it made last time. Files that are gone
from the first folder go from the copy too, except those you list as your own. It skips `.git`, `.blood`, `target`,
`node_modules`, programs, and files over 8 MB, and follows no links.

It needs `std.sys.Fs`, so grant `caps: [.Fs]`.
