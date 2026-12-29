---
status: mature
---

# Wait

A wait is a row of the plan whose next move cannot be made now. It answers
«what are we waiting for, and how will we notice it?». The row stays in the
task table of `o1/plan.md`, with an index in the `Dep.` column: `w<n>` if the
next move is external, `p<n>` if we hold it. A task sequenced after another one
is not a wait: it is a dependency (`plan`).

A wait without a way to recognize its end is an abandoned task that still looks
alive. That is why each one declares its cause, how the wake-up is recognized
and when we ask ourselves whether waiting still makes sense.

## Index and letter

The index (`w1`, `p2`) ties the row to a short legend under the table: the
letter says who keeps the time — the world or us — and the number is the address
of the gloss. The index belongs to the wait, not to the row: it is born with the
first free number of its letter and stays unchanged as long as the wait lives,
however the row moves in the table; once the wait is closed, the number becomes
free again (with `p1`, `p2`, `p4` taken the next pause is `p3`). A wait that
changes letter takes the first free number of the new one. So a reference in a
commit or between sessions stays true as long as the wait is open, while
renumbering in table order would rename intact rows. The legend follows the
order of the numbers, declares cause and wake-up condition and does not become a
second journal. Indexes and glosses correspond: a gloss without the row that
carries its index in `Dep.` is the remainder of a closed wait or of a task that
left the plan, and must be removed. An index without a gloss is a wait without a
cause. `build.py --check` flags both.

The letter is decided by who makes the next move, not by how much work is
left. A task with the code applied that waits for a real occurrence to
validate itself is `w`, even if it will then be up to us to check it: keeping
it `p` leaves it at the top and the rounds confirm it as next without there
being a move to make. That is why every `w` names the **signal** that reopens
it and how to recognize it («Wake-up»). The round looks for it; if it finds it,
the dependency dissolves, the row goes back up among the ready ones and the
`Next:` changes with that signal as cause.

The «us» of the `p` is the custodian with the agent: a wait held by the
custodian, by the agent or by both is a `p`, because cognition is shared. The
agent asks for a rethink when a `p` does not make sense to it, otherwise it
stays still. A composite wait takes the letter of the first expected move, and
the alternative wake-up stays in the gloss.

## Wake-up

The gloss of a `w` declares how the wake-up is recognized, in one of two
forms:

- `probe:` a deterministic check, that is a thing to query and a condition,
  that a tool evaluates without the model (`probe: nixpkgs naps2 >= 8.6.0`).
  Beyond the cadence of the tool the arrival cannot slip by;
- `arrival:` the expected fact and the channel it comes from: email, journal,
  session, a log, a round (`arrival: hearing outcome, by email`). The round
  recognizes it by comparing the incoming facts with the arrival `w`s. If the
  channel goes through the custodian, the round cannot notice it by itself. If
  instead the round does not read the channel because it lacks a permission or a
  tool, such as a mailbox in which it writes drafts but does not read the
  replies, the blindness is a gap to propose (`agent-as-user`), not a `by:` to
  renew.

An arrival can cover the wait only in part. When the `w` waits for the answer
to a request of ours, whoever recognizes the arrival compares its content with
what the request asked, read from the message sent or from the gloss, which
keeps it reachable for this reason. Every uncovered part comes out explicitly:
it stays in the `arrival:` of the `w`, becomes a move of ours (a `p` or a
`decide:`) or falls with the reason written, and the partial arrival is
signaled to the custodian in the report. An answer that dissolves the wait
without this comparison takes off the radar precisely the questions left open,
often the substantial ones (`economia` round, 2026-11-06: to a three-point
request the notary answers with only the list of documents, the wait closes
and the custodian recovers the two substantial points the next day).

Every `w` and every `p` also carries `by:`, the review date (`by: 2026-11-04`,
or the month alone, which counts as its last day). On a `w` that arrives from a
channel not read by the round it is a reminder deadline: past the date the
silence is the signal. Otherwise it is a relevance review, because the probe
guarantees that the arrival does not slip by, not that waiting for it still
makes sense. On a `p` it is the date by which we ask ourselves whether we still
keep it, and the question can involve the whole task.

When the term expires there are three outcomes: send a reminder (for a `p`,
resume), reclassify, or renew the `by:` with the reason in the gloss. Renewal
without a reason is the ritual postponement the term serves to prevent. The
reminder is an outward act and asks for the authority for that act: the
delegation of the cycle alone does not give it.

Terms are not deadlines: they are not in `## Deadlines` and do not count as
expired, but they enter the deadline check as review rows (`recurrence`).

The canon fixes the contract of the probe (deterministic, boolean, without the
model) and not its syntax. The condition lives in the gloss, written in the
closed vocabulary of the tool that evaluates it: the types it knows, such as an
issue, a version in a package repository, a log line. The interpreter lives in
`o3/`, the cadence in the adopter's config. So the probe is born and dies with
its wait, and a row of the plan never becomes a command: the tool executes only
the types it knows, and the cycle stays with the tool's permission. A tool that
checks the waits takes only the `w`s with `probe:` and brings up the rows with
an expired `by:`.

A wait that no type of the vocabulary can query declares `arrival:` and
`perceive` recognizes it: a new type enters the tool only when the case
repeats. The legend is prose, and the formatter can wrap inside a condition:
whoever extracts `probe:` and `by:` first joins the continuation lines of the
gloss.

`deadlines.py` lists the `arrival:` waits no probe evaluates, with their
arrival, at every run, so that `perceive` starts from the list and not from a
window over the channel: a reply that falls between two windows is otherwise
never compared (`economia`, 2026-12-24). An arrival that names an object a tool
can query, a thread, an issue, a file, is better written as a `probe:`.

A `w` can also declare `from:`, the actors, hosts or people its arrival depends
on, with the names of `world.md` (`from: tt-sviluppo`). The commit gate looks
for each name in the lines a change adds or removes outside the plan, and
prints the wait it touches: a decision that removes who would produce the
arrival shows its wait at the moment it is written, not at the review
(`method`, 2026-12-24). The names are proper: a common word such as «issue»
appears in half the changes of a repository (`method`, 14 of 30 commits,
measured on 2026-12-24) and the line would be skipped. The check is a signal,
it sees only the decisions written in the same repository, and `from:` is
optional.

## Window waits

Most waits cost nothing, or cost more and more but can be recovered by paying:
interest, penalties, voluntary corrections. A **window** wait is different: the
option can close and not reopen. If the closure has a date, its place is
`## Deadlines`. If it has none, such as a counterpart that can leave the scene,
no check that reasons by temporal distance will find it, and the index carries
an appended `!` (`w2!`).

The `!` means **perishable, not urgent**: a window can have months ahead and
still deserve watching. It says what the delay can cost, not how the wake-up is
recognized. The gloss adds **what closes the window** and **what remains if it
closes**: writing the fallback with its cost lets one choose to risk it. As
soon as the action that guards the window is put on the agenda, the date
replaces the marker. The deadline check lists the marked rows at every run,
without counting them as expired.

This section is a hypothesis, not a rule proven in use: up to 2026-10-05 the
marker had never appeared in the plans of seven adopters. Its absence alone
proves nothing, because a plan whose windows are all on the agenda has none. A
first real case that the marker helps to guard would support it; a window that
closed while its row carried no `!` would say that plan authors do not recognize
windows, and that the marker is the wrong remedy.

Connections:

- [plan](plan.md)
- [recurrence](recurrence.md)
- [tasks](tasks.md)
- [perceive](perceive.md)
- [agent-as-user](agent-as-user.md)
- [world-register](world-register.md)
- [constraint](constraint.md)
