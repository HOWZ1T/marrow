# acp

The client's side of the [Agent Client Protocol](https://agentclientprotocol.com), version 1, which editors and coding agents
speak to each other. It says what an agent's lines mean and writes the lines to send it, including permissions, forms,
settings and subagents.

It starts no program and waits for nothing: that's up to whoever uses it. Both sides send one JSON object per line.

```blood
send(acp.hello(1, acp.Client { name: "mine", title: "My editor", version: "1.0" }))
match acp.read(line) {
    .Update { session, what: .Said { text, .. } } => show(session, text)
    .Permission { id, options, .. } => send(acp.allow(id, options[0].id))
    _ => {}
}
```

`send` and `show` are yours. What it doesn't know comes as `Other`, so a newer agent doesn't break an older client.
Answer that with `acp.cannot`.

Google's `agy` tells of its plan and its subagents in a way of its own. They come as `Step.plan` and `Step.starts`. It also
takes in words during a turn as an ordinary `say`: see `Welcome.takes_over`.
