# job

Run one program at a time in the background, and get what it printed once it's done. For a loop that can't wait.

```blood
let j = job.Job.new()
let cmd = std.sys.command("blood")
std.sys.arg(mut cmd, "check")
let ok = j.start(cmd)
// Now and then:
if j.done() is .Some(text) { print(text) }
// At the end, which also stops a program that's still running:
job.Job.close(move j)
```

Starting another program stops the one that's running, along with whatever it started. Only standard output is kept.
