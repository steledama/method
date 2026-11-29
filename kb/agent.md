---
status: draft
---

# Agent

The agent is the actor that acts in and with the cognitive artifact: whoever
reads the knowledge base, queries it, changes it and uses it to act on the
world. It is distinct from the AGENTS.md file, which is only the operational
entry point to the instructions: that one addresses the agents, this node
describes who they are and how many levels they can have. This is the
theoretical register: in the operational vocabulary of the method «agent» is
the AI working in the repository, and the human who decides Goal, World and
authorizations is the **custodian**, a role a person holds.

The operational governance of the cycle can be delegated to the agent. Custody
remains the decision on purposes, territory and conditions of the delegation,
including its revocation; human presence in every step is not a requirement of
it (`consent`).

The human/LLM case presents an asymmetry: the human integrates the artifact
with personal experience and memory; the LLM rebuilds the context of the
project mostly from the persistent artifact, together with the current
request, tools and signals from the World. The KB is its formalized core, not
the whole model.

The pair is a particular case of a population of agents. Machines can differ
in capability, cost, locality and trust; an agent that plans and one that
executes may need different surfaces even when they read the same KB. This
articulation is a proposal of the method, to be stabilized in use.

Recognizing the population of agents instead of the pair has a consequence for
the method: the division of labor runs not only between human and LLM, but
between levels of agent by capability, by stage of the action cycle and by
trust in handling the data. The specification stage — the operational details
that live in `o2/` — then becomes also the interface with which a high-level
agent prepares the work for an executing agent. The node stays a draft because
an operational hierarchy must be stabilized when it emerges from real use.

This node describes actors, levels and division of labor. The effect of their
coupling on the cognition of the session and the asymmetry between the human
model and the model rebuilt by the LLM belong instead to `cognitive-system`.

Connections:

- [cognitive-artifact-design](cognitive-artifact-design.md)
- [claude](claude.md)
- [affordance-signifier](affordance-signifier.md)
- [system-image](system-image.md)
- [cognitive-system](cognitive-system.md)
- [knowledge-base](knowledge-base.md)
- [output](output.md)
- [action-cycle](action-cycle.md)
- [consent](consent.md)
- [session-messaging](session-messaging.md)
