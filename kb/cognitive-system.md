---
stato: bozza
---

# Cognitive system

The unit of analysis proposed by Edwin Hutchins to study cognition where it
really happens: not inside the head of a single individual, but in the
coupling between people, artifacts and environment. A cognitive system
comprises individuals, artifacts and the relations that bind them in a work
practice. Hutchins's thesis is that cognition is _distributed_ — not only
among the people of a group, but between people and tools, between mind and
world.

What is distributed is not only information but also processes:
representations and transformations propagate through agents and artifacts in
sequence. Hutchins shows it on ship navigation — plotting a course is not the
work of any single mind, but of the system made of crew, charts, instruments
and shared procedures. It is therefore not enclosed in the individual mind: it
must be analyzed in the propagation of representations across people, tools
and context.

Norman converges on the same conclusion, and it is a convergence within the
same UCSD family: person and artifact form a system whose capabilities can
exceed those of the isolated individual. In this reading the artifact is a
component that transforms the tasks and the capabilities of the system. In
_Things That Make Us Smart_ (Ch. 6) Norman treats distributed cognition
_citing Hutchins_: the world remembers for us by holding the state — a direct
echo of the `world` membrane — and the errors shared in the system become an
occasion for regenerative learning.

## Distributed cognition and extended mind

The **extended mind** of Clark and Chalmers holds that, under certain
conditions of coupling, external processes can be part of cognition: Otto's
notebook illustrates the _parity principle_ and _active externalism_. This
thesis is distinct from Hutchins's analysis of the propagation of
representations; the method uses both without treating them as a single
demonstration or attributing cognitive capabilities to every store.

In _Being There_, Clark analyzes body, environment and _scaffolding_. The «007
principle» invites one to exploit the information available in the world
instead of rebuilding it all internally. The critique of the mental model as a
passive archive suggests a design criterion to the method: the KB must support
understanding and decisions in practice, including a reasoned choice to wait.
The mere presence of files or the absence of an immediate action are not
enough to judge the cognitive coupling.

## The method's cognitive system

In the method the cognitive system is the coupling that comes to life in every
session: artifact (the KB, the output layer, the input layer) + human + LLM +
technical harness. It is where the cognition of the method happens. It is not
portable — it emerges from use and is recomposed when session, agents or
harness change.

This sets it apart from the cognitive artifact, which instead is portable: the
repository survives a change of model, of harness, of user. The method
cultivates the artifact _so that_ the system works; but artifact and system
are not the same thing.

## The human / LLM asymmetry

The method's cognitive system has a structural asymmetry between the agents
that read the artifact. This node treats the effect of the asymmetry on the
system; the population of agents, its levels and the division of labor live
in `agent`. For the human the artifact is external scaffolding for a mental
model they already have — a reminder, an anchor. For the LLM the artifact is
the main persistent model: it carries no reliable memory across sessions and
integrates the repository with the current request, tools and signals from the
World. Norman's user's model thus derives mostly from the system image — the
whole artifact, of which the KB is the formalized core — but does not
literally coincide with it.

The asymmetry has design consequences: the artifact must be explicit enough to
rebuild the context of the project, without requiring the memory of previous
sessions nor repeating every general knowledge already available. It is not an
easy balance — it is the tension that motivates the doubling of the output
layer into the two renderings for the agent and for the human reader (cf.
`affordance-signifier`), and that requires certain things (assumptions,
context, reasons for a decision) to be explicit in the artifact even when the
human would remember them.

## Genus and species

The method's cognitive system is structured on two orthogonal hierarchies not
to be overlapped.

_(A) Deployment stack_ — the cognitive system per session: the agent (the
LLM), the infrastructure (the harness) and the artifact (the method instance).
The three levels are not three "artifacts" of the same type — they are an
agent, an infrastructure and a representation. Calling them all by the same
name would erase the portability thesis, which lives in telling what is
portable (the representation) from what is replaceable (agent + harness).

_(B) Descent of the artifacts_ — genus → species: the method is the genus (a
portable artifact pattern), the adopting projects are the species (the same
pattern applied to a specific domain). Every species is a cognitive artifact
with its own goals and its own action cycles. Self-reference: `method` is a
cognitive artifact whose domain is "building domain cognitive artifacts" — of
second order, it applies to itself, and it is both the genus and a species one
can work on.

The link: the artifact in stack (A) is not a single thing — it is a _type_
with instances, that is hierarchy (B). This gives vocabulary to the cross-repo
observatory: the genus is what generalizes, the traits of the species are what
stays local. The README's question "what to generalize, what to keep local"
becomes precise.

## Tripartition

The three concepts — artifact, system, method — divide the work sharply:

- _cognitive artifact_: the designed and persistent external representation;
  what the method cultivates; portable
- _cognitive system_: the dynamic coupling of artifact, human and LLM in a
  session; where cognition happens; not portable
- _method_: the practice with which the artifact is cultivated so that the
  system performs

The distinction is operational: saying «the method is portable» means saying
«the artifact is portable» — the cognitive system is not, because it depends
on the agent and the harness available at that moment. The thesis of vendor
neutrality and of survival across model changes rests on this distinction.

## Riferimenti

- Edwin Hutchins, _Cognition in the Wild_ (MIT Press, 1995) — primary source
  on the cognitive system as a unit of analysis (cf. the sources section of
  `world.md`, medium OCR quality: check verbatim quotes on the scan). Cite by
  chapter; ch. 9 for the synthesis (do not mistake the properties of the
  sociocultural system for those of the individual mind).
- Andy Clark & David J. Chalmers, «The Extended Mind», _Analysis_ 58(1):7-19,
  1998; Andy Clark, _Being There_ (MIT Press, 1997) — ontological floor of the
  extended mind: active externalism, parity, scaffolding, 007 principle,
  mind-as-controller. Provenance in the sources section of `world.md`.
- Donald Norman, «Cognitive Artifacts», in J. Carroll (ed.), _Designing
  Interaction_ (Cambridge University Press, 1991) — definition of the
  cognitive artifact and of person-plus-artifact as a system.
- Donald Norman, _Things That Make Us Smart_ (Addison-Wesley, 1993), Ch. 3
  (representation, cf. `kb/cognitive-artifact.md`) and Ch. 6 «Distributed
  Cognition» (Norman's own distributed cognition, citing Hutchins).

Connessioni:

- [cognitive-artifact](cognitive-artifact.md)
- [action-cycle](action-cycle.md)
- [augmentation-system](augmentation-system.md)
- [system-image](system-image.md)
- [affordance-signifier](affordance-signifier.md)
- [knowledge-base](knowledge-base.md)
- [cognitive-artifact-design](cognitive-artifact-design.md)
- [agent](agent.md)
