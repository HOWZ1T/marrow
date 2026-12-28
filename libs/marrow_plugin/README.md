# marrow_plugin

Write a plugin for Marrow. A plugin is a program of its own: it reads what happened, and asks for things back.

```blood
namespace hello

pub fn main() needs { std.sys.Stdio } {
    let port = marrow_plugin.Port.new()
    while port.next() is .Some(e) {
        if e.on == "start" { marrow_plugin.send(marrow_plugin.Act { verb: "command", id: "hello.greet", title: "Say hello", keys: "Ctrl+H" }) }
        if e.on == "run" { marrow_plugin.send(marrow_plugin.Act { verb: "note", text: "Hello from ${e.path}" }) }
    }
}
```

In `package.blood`, give it `caps: [.Stdio]`, which is how it talks to Marrow. `wire.blood` lists every event
and every request, and Marrow's `PLUGINS.md` explains them.

`v0.2.0` of the bank matches Marrow as of December 2026.
