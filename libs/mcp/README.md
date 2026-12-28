# mcp

Offer tools to coding agents over the [Model Context Protocol](https://modelcontextprotocol.io). You say which tools there
are and carry them out. `mcp` answers everything else, for clients of the 2026-07-28 version and of those before it.

The agent starts your program and sends one JSON object per line on standard input. Answers go to standard output, and
nothing else may.

```blood
let me = mcp.Server { name: "clock", title: "Clock", version: "1.0", about: "Tells the time." }
let tools: Vec<mcp.Tool> = [mcp.Tool { name: "now", title: "The time", about: "What time it is.", input: "{\"type\":\"object\"}" }]
match mcp.read(line, me, tools) {
    .Reply(text) => print(text)
    .Call { ask, tool: _, args: _ } => print(mcp.done(ask, me, "Noon"))
    .Nothing => {}
}
```

`mcp.failed` says that a tool couldn't do it, in words the agent can act on. A call of a tool that isn't in your list never
reaches you.
