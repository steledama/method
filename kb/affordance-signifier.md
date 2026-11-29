---
status: draft
---

# Affordance and signifier

Donald Norman's distinction between what an artifact makes _possible_ and what
it _communicates_ about where and how to act. The 2013 revision of _The Design
of Everyday Things_ makes this distinction explicit in the opening chapter. It
completes the vocabulary of the action cycle: the seven stages describe the
_process_ of interaction, affordance and signifier describe how the artifact
_invites_ it. For the method it is the criterion that governs the output layer
even before the user decides to act: a node or a view is not correct just
because it is well formed, it is correct if it signals the possible action to
whoever reads it.

Norman takes _affordance_ from J. J. Gibson and bends it to his own use: not a
property of the object but a _relation_ between object and agent. This
relational nature is exactly the source of much of the confusion about the
term. The _signifier_ is the part that signals: Norman discusses it already in
2008 because the design community had bent "affordance" to mean the _signal_
(the icon to tap on a screen), collapsing two distinct things: the possible
action and the indication of where to perform it.

## Affordance: a relation, not a property

Affordance gathers the possibilities of interaction between an agent and
something in the world. It lives neither in the object nor in the agent, but
in their coupling: a flat surface at half height _affords_ leaning for an
adult human, not for an infant. Affordances exist even when they are not
perceivable, and for design what matters is their _visibility_: a perceived
affordance helps understand which actions are possible without needing labels
or instructions.

Two limit cases clarify the concept. The _anti-affordance_ prevents an action
(a wall that blocks the fall into the stairwell). The _perceived affordance_
can be false: a surface can look pressable without being so — it is a
misleading signifier, sometimes accidental, sometimes deliberate (games live on
this).

## Signifier: where and how to act

The signifier is a perceivable indicator that communicates the appropriate
behavior. The key distinction is that the affordance determines which actions
are possible, while the signifier communicates where to perform them. The
affordance says _what_ is possible; the signifier says _where and how_ to do
it.

Signifiers can be deliberate (the word PUSH on a door) or accidental (a
bookmark in a book signals its own position, but also — without intent — how
much is left to the end; a reader uses it to pace themselves). For whoever
receives the signal what matters is its usefulness, not whether it was placed
intentionally. What good design must ensure is the communication of the
purpose, structure and operation of the object to whoever uses it: that is the
role of the signifier.

## Why it matters for the method

An artifact of the method — a `kb/` node, a dashboard, an output view — has
_affordances_ (which actions it makes possible to whoever reads it) and needs
_signifiers_ (what it tells the reader about where and how to act). Much of the
work of the output layer, especially in the rendering meant for the human
reader, is adding signifiers: the thermometer, the diagram, the recommendation
next to the state make already possible actions recognizable. When a desired
action does not happen, one checks whether the affordance or the signifier is
missing. Waiting or consciously giving up can instead be a correct decision.

That the affordance is a _relation_ and not a property is not a terminological
detail: it suggests to the method a comparison with the agent–artifact
coupling studied by Hutchins and Clark (`cognitive-system`). The
correspondence is interpretive, not an identity between the theories. The
signifier is then what makes that relation _perceivable_ inside the
augmentation system — the means that brings the possible action to the
threshold of the act.

In the human/LLM case the method designs affordances and signifiers for both
readers. From this choice follows the possibility of different renderings of
the same content; their usefulness must be checked for each reader. The
rendering for the agent carries the signifiers it needs — structured facts,
explicit deadlines, state readable without inference; the rendering for the
human reader carries theirs — a view understandable at a glance. A node well
_signaled_ for the human can be mute for the machine, and vice versa. The
affordance/signifier distinction gives the criterion for designing both
without confusing them, and it is the natural completion of the four key
properties already used as quality criteria of the human rendering.

The agent does not read only nodes and views: it uses skills, prompts,
permissions and scripts, and there too affordances and signifiers must be
designed for it. The denial of a permission is its feedback, and the text that
asks it to adapt to a legitimate but denied gesture is a signifier that
compensates for a missing affordance. The specifics of this user and the
review criteria live in `agent-as-user`.

## Corollary: the name makes the function recognizable

When an output file has a single, deterministic producer, name, position and
extension should make its function and origin recognizable without opening
it. The stable function name takes precedence when inheriting the producer's
would create a collision or ambiguity: a new but ambiguous signifier is no
more honest than a stable one.

## References

- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (Basic Books, 2013), Ch. 1 "The Psychopathology of Everyday Things",
  sections _Affordances_ and _Signifiers_. The signifier is the main declared
  addition of the 2013 edition; the affordance was already in the first
  edition (1988), where Norman introduced the term into the world of design.
- Donald Norman, «Signifiers, not affordances», _Interactions_ 15(6), 2008, DOI
  10.1145/1409040.1409044; author's text on JND.org. It supports the
  distinction and documents its use before the revision of the book.
- Provenance in the `world.md` register (sources section). The EPUB used for
  the distillation is not observable in the current local surface: verbatim
  quotes require restoring a readable primary copy.

Connections:

- [action-cycle](action-cycle.md)
- [system-image](system-image.md)
- [processing-layers](processing-layers.md)
- [cognitive-system](cognitive-system.md)
- [output](output.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [cognitive-artifact-design](cognitive-artifact-design.md)
- [agent-as-user](agent-as-user.md)
