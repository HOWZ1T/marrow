# Reviewing agent changes

What Hemogen does with an agent's work. The agent proposes and you decide: nothing reaches your files until you
accept it, and your notes are how you talk back.

## Words

- **Proposal**: one task's changes, in a copy of the project.
- **Round**: one turn of the agent's work on a proposal. Sending notes starts the next round.
- **Piece**: what you review and decide on: a definition, or a block of lines in a file that isn't Blood.
- **Note**: something you wrote on a proposal, which the agent has to answer.

## Decided

- A proposal lives in a separate copy. Your files don't change until you accept.
- Notes go together when you press **Send notes**. One note can also go at once with **Send now**.
- Failed checks or tests warn you clearly, and you can still accept.
- The first version has all four extras: new access first, only what's new, fix it yourself, and make it a rule.

## The copy

- It starts from your files as they are on disk, including work you haven't committed.
- It has its own Git history, so an agent's Git commands can't touch yours.
- Files that Git ignores stay out, since they often hold secrets. Hemogen lists what it left out.
- Any agent can work in it, even one started by hand in a terminal. Review doesn't depend on the [agent panel](agents.md).
- You can open the copy. Its tests run in Blood's interpreter, and any that could reach the real disk, network or another program
  are left out. Blood works that out from what a test's code can do, so an agent can't talk its way past it. Hemogen uses Git there
  with a repository of its own and no hooks. To run a program from the copy, open a terminal there.
- Rejecting everything, or accepting the last piece, offers to delete the copy. It never goes without asking.

## Several projects

- One task can cover several projects, such as a library and the program that uses it. Open them all, and pick them when you start the
  agent. It gets a copy of each, and what it does in all of them is one change with one review.
- The review is in the project you started from. The others say in their **Review** panel where it is.
- The copies lie next to each other as the originals do, so a path from one to another leads to the copy.
- A program often takes a library from Git, at a version that was published. Hemogen checks it with the library as it is in the copy
  instead, by trying both as one workspace in a folder of its own. The agent's `check` and `test` tools do the same.
- Your own program goes on with the published library after you accept. It fits again once you've pushed the library and updated
  it there. The review says so.
- Where projects can't be one workspace, such as when both have a package with the same name, each is checked by itself.
- **Commit** makes a commit in every repository that has some of the change, all with the same message. If one of them has
  something in the way, such as files you staged, none is made.

## Seeing the change

- Pieces are grouped by definition, in the order: new access, then changed, new and removed definitions, then other files.
- **New access first**: a line at the top for every definition or package that can now reach files, the network, other programs,
  the environment or the system itself, and for every newly added package and what it may reach. What nothing in the project
  reached before is marked. Blood code has to say what it reaches, so nothing is run to find out. Changed scripts and C code
  are named as files whose reach Hemogen can't tell.
- Side by side or inline, with the changed words marked. A definition's callers are one press away.
- **Mark as seen** folds a piece away. It comes back when the agent changes it again. **Mark all as seen** does so for the whole
  change, and turns into **Mark all as unseen** once that's so.
- **Only what's new**: shows a piece as it differs from when you marked it as seen, and lists what the agent undid since.
- Constants that stand together, with no empty line between them, are one change, with the unchanged ones in between shown too.
  They're decided on together or by block.
- A definition that only moved is shown as moved.

## Contract first

- For a new agent, pick **Contract first**, or press **Ask for a contract first** on a review that's still empty. The agent then
  proposes how the code will look from outside before it writes any.
- A contract is Blood code in the copy: signatures and types, and tests that have only a name. A body that isn't written yet is
  `assert false`, which fits any result. So the compiler checks that it all fits together, and that's the only check that runs yet.
- You review it like any change: new access shows first, and notes go to the agent. There's nothing to accept.
- **Agree, write the code** tells the agent to go on. Notes you haven't sent go along with it.
- From then on the review says how much of the contract is written, and what isn't as agreed: another signature, something gone,
  something new that other code can use, a change to code nobody spoke about, or access that nothing in the contract has. The
  agent's own private functions don't count.
- For each of those, **That's fine** takes it into the contract, and **Note** asks the agent about it.

## Notes

- A note goes on a line, several lines, a definition or the whole proposal. Drag over the lines, or press one and then another to cover what's between.
- It's a **change request** or a **question**. Hemogen tells the agent that a question isn't a request to edit, and
  flags a round that edits code when all it was sent was questions.
- A note is a draft until it's sent. You can change or delete a draft.
- The agent answers every note with one of: **fixed**, with the edit it made; **explained**; or **disagreed**, with a reason.
  Hemogen lists the notes it didn't answer.
- Only you can close a note. You can reply, which opens it again.
- A note follows its definition by name when the code moves. If the definition is gone, the note stays on the proposal and
  shows the code it was about.
- An agent with [Hemogen's tools](agents.md#the-tools-it-gets) answers notes one by one while it works. Without them, it ends its
  reply with an answer for each.
- An agent that Hemogen runs gets notes at once, or when it's done with its turn. For one you run yourself, Hemogen copies
  them for you to paste, and its answers stay in its own window.
- **Make it a rule** adds the note to the project's `AGENTS.md`. You see the line and can edit it first.

## The checks Hemogen runs itself

- Once an agent is done with a turn, Hemogen runs the checks and tests on its version. What the agent says of its tests is never
  what counts. Without an agent that Hemogen runs, it does so when the copy has been quiet for about ten seconds.
- Tests run where they can't reach the real machine. The page says how many were left out for that.
- What fails is tried on how things were before as well. A test that already failed is counted apart, and doesn't warn you.
- When the tests pass, those that take input are tried on many more: up to 2,000 each, and fewer for slow ones. An input that
  fails is made as small as it goes, and shows as a card with the values in the test when it failed.
- A failing input is kept, and every later version is tried on it. **Replay** does so right away. If the agent takes out the test
  or changes what it takes, the card says that instead.
- **Ask the agent to fix it** sends it what fails, with the input that a test failed on.
- The **Agents** list and the number on the project show it too, so you needn't open the review to know.
- Any change in the copy makes a result out of date, and the next run starts by itself.

## Deciding

- Accept or reject a block, a definition, a file or the whole proposal. A rejection can carry a reason, which is sent as a note.
- **Accepting part is checked** first: Hemogen tries your files plus the accepted pieces, and if they need another piece
  to compile it names it and offers to accept both.
- If you changed the same code meanwhile, Hemogen merges the two. Where it can't, it shows both and you choose.
- Accepting over failed checks or tests asks once more, naming what fails. After you've said yes, it doesn't ask again for that
  version.
- **Undo** takes back the last accept, as long as you haven't edited that code since. If you have, Hemogen shows both.
- An accepted piece that a later round changes comes back for review.
- **Fix it yourself**: **Edit** opens the definition in the agent's copy, in a tab that says so. Your own files stay as they are.
  The agent hears what you changed with your next message, whatever that's about, and the conversation says it was told. If it
  changes the same definition after that, the page points it out and can put yours back.
- Only what you save in Hemogen counts as yours. Anything else that changes a file in the copy is taken for the agent's.

How accepting works underneath: an accepted piece goes into your file and into Hemogen's record of how things were at the
start. So it no longer differs, and shows up again only if the agent changes it again. Rejecting puts the start back into
the agent's copy. Before a file changes, it's kept in the proposal's `undo` folder.

## Finishing

- **Finish** opens a page with how it stands: what you accepted and rejected, what's still open, notes that aren't closed, and what
  Hemogen's own checks and tests said. Once nothing is left to decide, that's what the review shows.
- **Commit** puts only what you accepted in a commit, on the branch you're on. Your own changes stay uncommitted, even in the
  same files. The message is drafted from the task and what changed, and you edit it before anything happens. Your hooks and
  signing run as always.
- Any file can stay out for now. Where your own uncommitted changes are in the same place as what you accepted, the file stays out
  unless you put it in whole. With something staged already, Hemogen asks you to commit or unstage that first.
- **Go back to this** puts the agent's copy back to how it was before something you said. What you accepted stays, your files
  don't change, and you can undo it. The agent hears of it with your next message. Hemogen keeps the last 20 of these points.
- For an agent you run yourself, there's a point for each time you copied notes.

How a commit is made: every accept keeps the file as it was and as it became. Those changes, put on top of the file in your last
commit, make the file that's committed. The files you work in aren't touched.

## Not in the first version

- Several agents on one proposal, or several people reviewing.
- Reviewing pull requests from GitHub.
- An agent that reviews another agent's work.
