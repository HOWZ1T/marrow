# Working with agents

Hemogen starts coding agents, shows what they and their subagents do, and lets you talk with them. An agent always works in
a copy of your project, and [review](agent-review.md) is where you decide what comes back.

## Setting one up

Hemogen talks to agents over the [Agent Client Protocol](https://agentclientprotocol.com). Claude Code and Codex each need a
small program that speaks it, which installs with npm (it comes with [Node.js](https://nodejs.org) 22 or newer):

```sh
npm install -g @agentclientprotocol/claude-agent-acp    # Claude Code
npm install -g @agentclientprotocol/codex-acp           # Codex
```

Gemini runs in Google's [Antigravity CLI](https://antigravity.google/docs/cli/acp/), `agy`, which speaks it by itself. It needs
version 1.5 or newer. In PowerShell:

```sh
irm https://antigravity.google/cli/install.ps1 | iex
```

**New agent** says when one is missing, and can run the command for you in a terminal. The agent uses its own account. If you
aren't signed in, its tab says so and offers to open the sign-in. For Gemini that's **Sign in: Continue with Google**, which works
with a personal account. Google's older Gemini CLI no longer does. Signing in with a Gemini API key isn't offered here.

Any other agent that speaks the protocol goes in `settings.json`, with a name and its command:

```json
"agents": {"My agent": "my-agent --acp"}
```

A name Hemogen knows, such as `Claude Code`, replaces the command it would use.

## Starting one

`Ctrl+Shift+A`, or **New agent** in the **Agents** panel. Pick the agent and the projects, write the task in the box, and press
Enter. Hemogen makes a copy of each project and starts the agent there. With several projects it's one task with one
review: see [Several projects](agent-review.md#several-projects).

**Contract first** has it propose signatures, access and test names before it writes any code. See
[agent-review.md](agent-review.md#contract-first).

## Talking with it

- The box at the foot of the tab takes as much text as you like: `Shift+Enter` starts a new line, and longer text scrolls. Drag the
  line above it to make it taller, for every such box and the next time too. Two presses on that line fit it to its text again.
- Steps between two things the agent says take one line, such as `Read 6 files, ran 2 commands`. While it works, that line shows the step
  it's at. Press it to see every step, and press one with an arrow to see the change or the output. A step that
  didn't work stays in sight, and so does anything that waits for you.
- **The model, the effort and the permission mode** are at the bottom left of the box. A change counts from there on, also while the
  agent works. A new task starts with what you used last, and you can change it in **New agent** before it starts. To
  always start with the same, use **Choose defaults** in **Settings**. A mode that lets the agent do anything without asking shows
  in the warning color. Hemogen starts an agent once a day, without a task or a project, to ask what it has to offer.
- **How much is used up** is at the bottom right of the box: the plan's 5-hour and weekly limits, how full the conversation is, and what
  the task cost. Rest the pointer on one for the details, such as when it resets. From 75% it shows in the warning color. It's what the
  agent says, so what it doesn't tell isn't there: Claude Code and Codex need a recent connector (`claude-agent-acp` 0.117,
  `codex-acp` 2.14), and Gemini needs `agy` 1.5.22. With an API key there are no such limits.
- If an agent has other settings, pressing the line under the title shows them.
- What you send while it works waits until its turn is over. **Send now** beside a waiting message, or `Ctrl+Shift+Enter`, gives it
  to the agent right away: it takes that in at its next step and works on. Claude Code, Codex and Gemini can all do this. While
  Gemini waits for your answer to something, it gets the message right after that. An agent that can't is stopped, and goes on
  with what you said. **Take it back** removes one and copies it.
- When it asks for leave to do something, or asks a question, the choices are in its tab. A question from a subagent
  shows in both tabs.
- **Stop** ends the turn, and you can still reply. If it doesn't stop, **End it now** ends the program.
- The conversation is kept with the proposal, and goes when you delete that. Reply to an old one, even after a restart, and
  the agent picks it up again if it still remembers it.

## The list

The **Agents** panel lists every agent in every open project, its subagents below it, and what each does now and for how
long. Press one to open its tab. The number on a project counts the agents there that wait: for an answer, for a sign-in, or for you
to review what they changed. `Ctrl+Alt+A` goes to one that asked something.

An agent stops when you close its project or Hemogen, and both ask first while it works. One with nothing to do for ten
minutes lets go of its memory, and starts again when you reply.

## The tools it gets

Every agent that Hemogen starts gets these, over the [Model Context Protocol](https://modelcontextprotocol.io):

| Tool | What it does |
|---|---|
| `guide` | looks something up in Blood's own guide: a topic, the name of a refusal, or a few words |
| `definition` | shows the source of a definition, or only its signature |
| `users` | lists everything that uses a definition |
| `check` | checks the project, and adds what the guide says of each refusal |
| `test` | runs tests in Blood's interpreter, on a thousand inputs each if asked, or on one that failed |
| `notes` | reads your review notes that wait for an answer |
| `answer_note` | answers one, which shows in the review right away |
| `board_list` | lists the project's Kanban channels and items, with optional filters |
| `board_get` | reads full details, checkable exit criteria, and comments of one Kanban item |
| `board_create` | creates a new Kanban item with title, channel, description, priority, tags, assignee, and exit criteria |
| `board_update` | updates an existing Kanban item's title, description, priority, tags, or assignee |
| `board_move` | moves a Kanban item to another channel (enforces exit criteria on done-gated channels) |
| `board_criterion` | adds a new exit criterion or checks/unchecks an existing one |
| `board_comment` | posts a timestamped comment on a Kanban item |

`test` leaves out every test that could reach the real disk, network, clock or another program, and lists them. Blood works
that out from what a test's code can do. So an agent can't use it to get around its own sandbox or your permission settings.

An agent that you start yourself can have them too. In the copy that **Terminal there** opens, or in any Blood project, run
the line for yours once:

```sh
claude mcp add hemogen -- hemogen --tools .
codex mcp add hemogen -- hemogen --tools .
```

Use the full path of `hemogen.exe` in place of the second `hemogen` if it isn't on your PATH. Notes are only there in a copy.

## What to know

- The copy keeps an agent's edits away from your files, but it isn't a locked room. A command the agent runs can do whatever
  you can do. That's what its own permission setting is for.
- You can't write to a subagent. Only the agent that started it can. You can stop one if the agent allows it.
- What Hemogen shows of subagents comes from the agent. Gemini only says that it starts one and with what task, so its subagents
  are listed without their steps, and count as at work until the turn is over. One that doesn't report them at all shows each as
  a step.
