---
status: mature
---

# System image

Donald Norman's concept for explaining how the understanding of a system forms
at a distance, without the designer and the user being able to talk to each
other. The _system image_ comprises all the information the built structure
lets one perceive: form, behavior, documentation, signifiers. It is the vertex
that carries the whole weight of the communication between two minds that do
not meet. For the method it is the key concept of the shared layer: the
**artifact** _is_ the system image through which two agents — the human over
time and the LLM across sessions — form their understanding of the work,
because it is their persistent shared channel; the KB is its core of
formalized knowledge, not its synonym.

Norman builds the concept on two layers. A _conceptual model_ is a simplified
explanation of how something works, useful without having to reproduce its
whole structure — the folders and icons on the screen are an effective model,
even though there is no folder inside the computer. A _mental model_ is the
conceptual model in the mind of whoever uses it. Different people hold
different models of the same object, and the same person can hold more than
one, even in conflict.

## The triangle: design model, system image, user's model

Norman arranges three vertices. The _design model_ is the designer's
conception of the product. The product, once built, is isolated from them — it
sits on the user's kitchen counter. The _system image_ is what can be
perceived from the physical structure built, documentation and signifiers
included. The _user's model_ arises from the system image, through
interaction with the product.

The designer would like the user's model to coincide with their own, but
cannot communicate it directly: the whole weight of the communication falls on
the system image. Everything they wanted to say must be readable in the
artifact. When the system image is inconsistent, incomplete or contradictory,
the user cannot use the system. Good conceptual models therefore depend on
good communication built into the product.

## Simplified models and assumptions

A conceptual model is useful precisely because it simplifies, but only as long
as the assumptions that hold it up hold. Norman's example is the cloud — the
model "the document is on my screen" works as long as the connection holds;
when it drops, the model can no longer explain anything. A good conceptual
model serves above all to understand what to do when things do not go as
expected: without it, one operates by rote, blindly, and when the new
situation comes one does not know how to react.

A classification rule can stop holding when the data change. The safeguard is
to make explicit the assumption that holds it up and the condition that
requires revisiting it (`cognitive-fidelity`). The reader can thus understand
whether the rule is still applicable even without whoever wrote it.

## Why it matters for the method

In the method the system image comprises the whole artifact: README,
registers, cycle collections, KB and views. The KB is its core of formalized
knowledge; it does not coincide with the whole medium. The processing levels
of `processing-layers` are a lens on the use of the surfaces, not a partition
that confines the system image to one altitude of the cycle.

Human and LLM can communicate during the session, but the continuity of the
work must not depend on that conversation. The artifact makes assumptions,
context and reasons for decisions rebuildable. Git also keeps messages and
rationales: it is not foreign to the system, but a reason needed by the
current work must be exposed in the nodes or in the open threads, without
forcing the reader to rebuild its history.

The distinction between system image and reader's model holds for both
agents. The LLM uses the artifact as the main persistent context of the
project, integrating it with request, tools and signals; the human adds
personal experience and memory to it (`cognitive-system`). Designing
renderings suited to the different readers means making the same content
accessible without assuming identity of mental models or of paths of
understanding.

## References

- Donald Norman, _The Design of Everyday Things_, Revised and Expanded Edition
  (Basic Books, 2013), Ch. 1 "The Psychopathology of Everyday Things",
  sections _Conceptual Models_ and _The System Image_ (Figure 1.11, the
  triangle design model / system image / user's model).
- Provenance in the `world.md` register (sources section). The EPUB used for
  the distillation is not observable in the current local surface: before
  using the verbatim formulations a readable primary copy must be restored.

Connections:

- [affordance-signifier](affordance-signifier.md)
- [cognitive-system](cognitive-system.md)
- [action-cycle](action-cycle.md)
- [processing-layers](processing-layers.md)
- [knowledge-base](knowledge-base.md)
- [kb-content-typology](kb-content-typology.md)
- [cognitive-fidelity](cognitive-fidelity.md)
- [cognitive-artifact-design](cognitive-artifact-design.md)
- [agent](agent.md)
