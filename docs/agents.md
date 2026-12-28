# Working with agents

Marrow starts coding agents, shows what they and their subagents do, and lets you talk with them. An agent always works in
a copy of your project, and [review](agent-review.md) is where you decide what comes back.

## Setting one up

Marrow talks to agents over the [Agent Client Protocol](https://agentclientprotocol.com). Claude Code and Codex each need a
small program that speaks it, which installs with npm (it comes with [Node.js](https://nodejs.org) 22 or newer):

```sh
npm install -g @agentclientprotocol/claude-agent-acp    # Claude Code
npm install -g @agentclientprotocol/codex-acp           # Codex
```

**New agent** says when one is missing, and can run the command for you in a terminal. The agent uses its own account. If you
aren't signed in, its tab says so and offers to open the sign-in.

Any other agent that speaks the protocol goes in `settings.json`, with a name and its command:

```json
"agents": {"My agent": "my-agent --acp"}
```

A name Marrow knows, such as `Claude Code`, replaces the command it would use.

## Starting one

`Ctrl+Shift+A`, or **New agent** in the **Agents** panel. Pick the agent and the projects, write the task in the box, and press
Enter. Marrow makes a copy of each project and starts the agent there. With several projects, the agent is listed with the
one you started it from, and each project's **Review** has its own part of the change.

**Contract first** has it propose signatures, access and test names before it writes any code. See
[agent-review.md](agent-review.md#contract-first).

## Talking with it

- Each step shows as a line. One with an arrow folds out to show the change or the output.
- Press the line under the title for the agent's own settings, such as its model and what it may do without asking. Marrow
  starts it with whatever the agent uses by itself.
- What you send while it works waits until its turn is over. **Send now** beside a waiting message, or `Ctrl+Shift+Enter`, gives it
  to the agent right away: it takes that in at its next step and works on. Claude Code and Codex can both do this. An agent that
  can't is stopped, and goes on with what you said. **Take it back** removes one and copies it.
- When it asks for leave to do something, or asks a question, the choices are in its tab. A question from a subagent
  shows in both tabs.
- **Stop** ends the turn, and you can still reply. If it doesn't stop, **End it now** ends the program.
- The conversation is kept with the proposal, and goes when you delete that. Reply to an old one, even after a restart, and
  the agent picks it up again if it still remembers it.

## The list

The **Agents** panel lists every agent in every open project, its subagents below it, and what each does now and for how
long. Press one to open its tab. The number on a project counts the agents there that wait: for an answer, for a sign-in, or for you
to review what they changed. `Ctrl+Alt+A` goes to one that asked something.

An agent stops when you close its project or Marrow, and both ask first while it works. One with nothing to do for ten
minutes lets go of its memory, and starts again when you reply.

## The tools it gets

Every agent that Marrow starts gets these, over the [Model Context Protocol](https://modelcontextprotocol.io):

| Tool | What it does |
|---|---|
| `guide` | looks something up in Blood's own guide: a topic, the name of a refusal, or a few words |
| `definition` | shows the source of a definition, or only its signature |
| `users` | lists everything that uses a definition |
| `check` | checks the project, and adds what the guide says of each refusal |
| `test` | runs tests in Blood's interpreter, on a thousand inputs each if asked, or on one that failed |
| `notes` | reads your review notes that wait for an answer |
| `answer_note` | answers one, which shows in the review right away |

`test` leaves out every test that could reach the real disk, network, clock or another program, and lists them. Blood works
that out from what a test's code can do. So an agent can't use it to get around its own sandbox or your permission settings.

An agent that you start yourself can have them too. In the copy that **Terminal there** opens, or in any Blood project, run
the line for yours once:

```sh
claude mcp add marrow -- marrow --tools .
codex mcp add marrow -- marrow --tools .
```

Use the full path of `marrow.exe` in place of the second `marrow` if it isn't on your PATH. Notes are only there in a copy.

## What to know

- The copy keeps an agent's edits away from your files, but it isn't a locked room. A command the agent runs can do whatever
  you can do. That's what its own permission setting is for.
- You can't write to a subagent. Only the agent that started it can. You can stop one if the agent allows it.
- What Marrow shows of subagents comes from the agent. One that doesn't report them shows each as a step.
