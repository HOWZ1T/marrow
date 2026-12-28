# hemogen_plugin

Write a plugin for Hemogen. A plugin is a program of its own: it reads what happened, and asks for things back.

```blood
namespace hello

pub fn main() needs { std.sys.Stdio } {
    let port = hemogen_plugin.Port.new()
    while port.next() is .Some(e) {
        if e.on == "start" { hemogen_plugin.send(hemogen_plugin.Act { verb: "command", id: "hello.greet", title: "Say hello", keys: "Ctrl+H" }) }
        if e.on == "run" { hemogen_plugin.send(hemogen_plugin.Act { verb: "note", text: "Hello from ${e.path}" }) }
    }
}
```

In `package.blood`, give it `caps: [.Stdio]`, which is how it talks to Hemogen. `wire.blood` lists every event
and every request, and Hemogen's `PLUGINS.md` explains them.

`v0.3.0` of the bank matches Hemogen as of December 2026.
