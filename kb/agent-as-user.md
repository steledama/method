---
status: draft
---

# Agent as user

The agent is a full user of the tool, as much as the human reader. It uses
skills, prompts, `CLAUDE.md`, harness permissions, scripts, exit codes and
error messages as the custodian uses views and nodes: they are its part of the
system image. Norman's design criteria, affordance, signifier, constraint and
feedback, apply to it too, and not only to the artifacts read by the human.
Designing the artifact means designing also the surface on which the agent
acts, with the same care and with review criteria of its own.

## The specifics of the agent

The agent is not a faster human reader. Three traits change the design:

- it rereads everything at every run: every line of a skill or of a prompt is
  paid at every invocation, not once. A long skill is a recurring cost; the
  suitable form is a short core with the branches in separate files, read only
  when the branch is due. The list of skills is paid too: every available
  skill brings its description into every session, used or not;
- it does not remember across sessions: what it learns in one round is not
  there in the next. A lesson lasts only if it becomes structure, that is a
  tool, a permission, a schema or a test. A written instruction must be
  reread forever and works only if it is read and followed every time;
- it pays every denial in turns: a denied command costs at least one round of
  attempt and fallback, and a compound command with a single piece not
  granted is denied as a whole.

A signal rendered only for the human eye is mute for the agent that reads
text. Color, the dimmed grey of a suggestion, the position on a screen
disappear in the textual form: a harness suggestion in the input field then
gets confused with a message written and not sent. The signal must be sought
in the form that keeps it, for example the ANSI codes of a terminal, or made
explicit. Where the check stays fragile and a mistake costs little, the rule
can drop it instead: session messages are sent without reading the input
field, and a merged message is sent again (`group-communication`).

## The denial is a perception

A permission denial is the feedback the agent receives from the tool, in
Norman's sense: it says that the attempted action is not allowed. For the
artifact it is a perception of the cycle, not an incident to absorb. Every
denial is classified in one of three ways:

- intended constraint: the guardrail worked, the action really had to be
  prevented. The constraint stays; at most the feedback is improved, with a
  clearer message or a signal at the point of use that saves the turn;
- gap: the gesture was legitimate and the tool did not foresee it. The
  permission is widened or a dedicated, allowed tool is provided that performs
  the gesture safely;
- harness friction: the gesture was legitimate, but the deny comes from the
  permission grammar of the harness, not from a rule of the repository, and no
  allow opens it. The case is brace expansion, which Claude Code in `dontAsk`
  mode denied even with the command among the allows (2.1.303); on 2.1.311 a
  quoted brace passes (`nixos` `91f6ef2`): the friction follows the version,
  and the class is rechecked when it changes. It is not an intended
  constraint, because it protects nothing, nor a gap that can be closed on the
  permission. It is recorded with its cost in turns: if the relaunch succeeds
  at the first attempt the feedback of the denial is enough; if it recurs, a
  signal at the point of use is legitimate, because there is a real
  constraint behind it, or the dedicated tool makes superfluous the spelling
  the harness stops. A recurrence verified after the adoption can ask for a
  tool, not another sentence: the case is `o3/last_round.py`, born from the
  unquoted parentheses in the `git log` calls that open the round, denied in
  thirteen rounds of four repositories in one week of November 2026.

The class depends on the context, not on the command. Affordance is a relation
between agent and artifact, and the same deny can be a constraint in one
context and a gap in another. An act on the World denied to an executing
agent can be the legitimate gesture of a session with the custodian.
Classification is therefore done by context of use: session with the
custodian, delegated cycle, executing agent.

The class rests on an established cause, not an intuited one. The deny fires
on a spelling, and the spelling the agent believes it used is not always the
one that stopped the command: the check is the successful attempt that
follows, and the difference between the denied command and the one that
passed isolates the cause. The case is the nixos round of 2026-10-22: a denial
recorded as «compound `cd`, agent's error» on a command without `cd`, in the
same round in which a `cd … &&` had passed; the successful relaunch expanded
the brace expansion `{eval,exec,…}` into the paths and dropped the final
`cat`, which is among the allows. The isolated test with only the allows
`wc *` and `cat *` (Claude Code 2.1.303, `dontAsk`) denied the two commands
with braces and let the others pass, with or without `&& cat`: the cause is
the brace, a harness friction. A class given on an intuited cause writes a
false diagnosis into the task, which the next round reads as fact.

An abandoned gesture has no successful attempt from which to read the cause:
the agent takes the denial and gives up. If the gesture was legitimate, the
loss is not the turn but the perception the gesture would have given, and the
denial counts as a probable gap, with the cause as a declared hypothesis,
until an isolated test establishes it: in the following round, which launches
its pieces one at a time, or in session with the custodian. The case is the
nixos round of 2026-10-24: `home-manager generations | head -2; cd … && jq …`
denied and never retried, while the home on `deck` was one commit behind and
no other tool of the round could see it.

The report of the round also classifies with these three classes, with the
established cause or the hypothesis. A label outside the classes, such as «my
errors», reaches the next round already written and takes the place of the
diagnosis: perception rereads it as a hypothesis and reclassifies on the
transcript.

## The sign

A gap is never closed with a sign in the skill that asks the agent to adapt.
It would be the word PUSH on the door: the signal compensates for a design
that does not communicate by itself, and for a reader without memory it is the
worst case, because it is paid at every run and holds only as long as it is
read and followed. The boundary is sharp. A line that announces an intended
constraint, at the point where the gesture is performed, is a legitimate
signifier: it saves a turn and has a real constraint behind it that holds even
if the line is not read. A ban written without a constraint behind it, or an
instruction that asks to work around a legitimate but denied gesture, is a
sign and points to a gap to close on the tool.

## The error is a perception

What holds for the denial holds for every error, the custodian's or the
agent's: it is a perception of the system, not a fault to absorb. Calling it
«human error», or «agent error», closes the inquiry at the person and spares
the system the question that matters: it happened, can it be kept from
happening again, and at which level? For the agent the question is sharper,
because it does not remember: a lesson it is only told is lost at the next
session, and the same error comes back.

What recurs is the class, not the instance: the answer is designed for the
class. Three levels, in rising order of cost to build and falling order of
cost at every run:

- **sign**: a sentence in a skill or a ban in `CLAUDE.md`. Paid at every run,
  it holds only while it is read and followed («The sign» above);
- **procedure**: a step added to a protocol. It names the gesture but still
  leaves it to attention, which is what failed;
- **structure**: a constraint, a mapping or a feedback that makes the right
  act the natural one, or the wrong one visible where it happens: a field the
  tool reads, a check of the gate, a `probe:` a tool evaluates. It costs a
  build and something more to read, but it is read when it is due, not at
  every run.

The level is chosen by recurrence and cost, not by reflex: a structure for
every slip is the baroque complexity the method guards against
([tripartite arms](../i3/tripartite-skill-arms.md)). An error caught by the
custodian rather than by a stage is itself the signal that no structure
covered it.

Two cases of 2026-12-24 share one class, a wait checked by the agent's
attention instead of by a structure. In `method`, a wait outlived the
decision that removed who would produce its arrival: the decision lived in
one task, the wait in the plan, and nothing mapped one onto the other. In
`economia`, a wait whose arrival named a mail thread was read on the window
of new mail, and the reply that fell outside it stayed unseen for five days.
The structural candidates are a wait that names the actor or the object its
arrival depends on, and an arrival written as a `probe:` a tool evaluates; two
cases, a hypothesis until a third.

## Review criteria

For skills, prompts, permissions and scripts:

- is every gesture the skill or the prompt requires granted in the context in
  which the skill runs?
- does every written ban have a real constraint behind it, or does it cover a
  gap?
- does the deny guard the gesture or only one of its spellings? If an
  equivalent form passes, the deny costs denials without protecting and is a
  sign disguised as a constraint: it is removed, and the guard goes where the
  gesture is decided. The case is full staging, denied as `git add -A` and
  granted as `git add` of a folder; the real check is the comparison of
  `git status` before staging. The opposite failure is a deny wider than the
  gesture: `git merge*` denied the read-only `git merge-base` and `git config*`
  a read of the configuration (`method`, 2026-12-24). The irreversible acts
  it meant to guard, such as rewriting the published history, are guarded
  where they happen, on the remote or in a hook, not on the command's
  spelling. A proposal to change another repository's permissions cites
  the rules it touches one by one, from `skill_tools.py permissions`, never
  «the block»: a deny block mixes constraints of different kinds, such as git
  and the ban on sending mail (`economia` and `salute`, 2026-12-24);
- are the recorded denials classified, and is each one closed on the
  constraint or on the tool?
- how much does the skill weigh at every run, and which branches can live in
  files read only when needed?
- does a recurring and fragile gesture, such as a compound write on a
  register, have a dedicated script with a name and an exit that signal its
  function?
- does the feedback of an intended constraint tell the agent what to do
  instead?
- does a tool that emits a time give it in the local time in which reports and
  commits are written, alone or next to UTC? The final `Z` is a signal the
  agent loses: the `salute` round of 2026-10-28 read a `modified_at` in UTC as
  local time and wrote 2:00 instead of 3:00. The fix lies in the tool's
  output, not in an instruction that asks to convert.
- is every error of the round, the custodian's or the agent's, answered at a
  declared level (sign, procedure, structure), with the reason for the level?

The review belongs to whoever designs the artifact, in session with the
custodian when it touches permissions or prescriptions. The agent perceives
and proposes; it does not widen its own perimeter by itself.

## References

- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (Basic Books, 2013), Ch. 1 «The Psychopathology of Everyday Things»: the
  door that needs a label to be used as the sign of a design that does not
  communicate; signifier and feedback. Ch. 4 «Knowing What to Do:
  Constraints, Discoverability, and Feedback». Provenance and limit of the
  local copy in the `world.md` register.
- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (Basic Books, 2013), Ch. 5 «Human Error? No, Bad Design»: error as a design
  problem, the search for root causes. Cited from memory: the local copy is
  not observable (`world.md`), verbatim verification suspended.

Connections:

- [affordance-signifier](affordance-signifier.md)
- [constraint](constraint.md)
- [agent](agent.md)
- [skill](skill.md)
- [claude](claude.md)
- [perceive](perceive.md)
- [system-image](system-image.md)
- [cognitive-system](cognitive-system.md)
- [skill-composition](skill-composition.md)
- [group-communication](group-communication.md)
