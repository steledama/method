---
title: "Shared cognition"
subtitle: "Methodological framework and cross-repo observatory for designing
  artifacts that support shared cognition between humans and artificial
  intelligence models through a knowledge base (KB) and versioned surfaces of
  the action cycle"
author: "Stefano Pompa · stefano.pompa@gmail.com · github.com/steledama/method"
date: "2026.07.05"
ciclo: dev
---

## LLM, harness, artifact {.img data-background-image="assets/llm-harness-method.png" data-background-size="contain" data-background-color="#fef9e6"}

## Artifact, system, method {.img data-background-image="assets/artifact-system-method.png" data-background-size="contain" data-background-color="#fef9e6"}

## The action cycle (Norman) {.img data-background-image="assets/action-cycle-norman.png" data-background-size="contain" data-background-color="#fefaea"}

## From Norman's cycle to the method

- the poles are not executed: the **goal** motivates, the **world** is cut out
  by relevance guided by the goal
- six acts, six versioned surfaces: plans, tasks, prescriptions · perceptions,
  interpretations, comparisons
- at every stage the human inspects and the LLM comes back in without
  rebuilding: more transparency, more control
- the reflective alone does not move, the visceral alone is blind: the levels
  serve each other

## The method's rereading {.img data-background-image="assets/action-cycle-method.png" data-background-size="contain" data-background-color="#fefbea"}

## Reading the cycle

- i1 captures, i2 interprets, i3 judges against the Goal: valence enters in
  the comparison
- the World depends on the cycle: the domain in the runtime, the artifact in
  development; it can have its own Git history
- a task has a result and concrete conditions; it does not automatically
  coincide with an operation in Leontiev's sense
- the KB informs understanding together with request, tools and signals; the
  system image comprises the whole artifact

## Runtime cycle and development meta-cycle

- the runtime cycle is the main loop: the artifact acts on the domain and reads
  back its response
- the development meta-cycle shapes the machine that makes runtime possible
- dev is not a second loop beside runtime: it is the reflective loop above it
- portability is a quality of the runtime machine, not a replacement for the
  domain

## Runtime cycle / development meta-cycle {.img data-background-image="assets/development-meta-cycle.png" data-background-size="contain" data-background-color="#fcf6e3"}

## Development of the method {.img data-background-image="assets/method-development-loop.png" data-background-size="contain" data-background-color="#fdf8e5"}

## Artifact, KB, world {.img data-background-image="assets/artifact-kb-world.png" data-background-size="contain" data-background-color="#fef9e6"}

## A lens on the visceral level: `o3 <-> i1` {.hero}

Prescriptions prepare the action.

Perceptions capture the signal of the world.

Here the cycle hooks into reality.

## A lens on the behavioral level: `o2 <-> i2` {.hero}

Interpretations **reveal**, tasks **resolve**.

When a solution becomes stable, it settles into the nodes of the KB.

The KB, together with the data of the world, orients new interpretations.

## A lens on the reflective level: `o1 <-> i3` {.hero}

Comparisons reveal tensions, priorities and drift.

Plans resolve by orienting future work.

Here the cycle decides what matters and where to go.

## Three levels, one KB {.hero}

The visceral hooks into the world.

The behavioral turns signals into work.

The reflective governs meaning and direction.

The KB holds what must survive the single round.

## Checking maturity

- an empty queue and recurring activities are clues: runtime outcomes and
  updated signals are needed
- waiting or giving up can be an informed decision; inaction alone does not
  prove a defect
- function and content guide placement; different rhythms help to separate
  responsibilities
- sources support attributions; analogies and hypotheses of the method stay
  declared as such

## Useful separations

- stable knowledge in the **KB**
- signals, interpretations and verdicts kept distinct
- synthetic plan and operational specifications kept separate
- consumable tasks distinct from permanent skills
- history entrusted to **Git**, not accumulated in the documents
- deterministic tools separate from judgment
- **Goal** and **World** explicit as boundaries
- development of the artifact distinct from its use in the domain

## Conclusions {.hero}

Human and agent collaborate through a **persistent artifact** that keeps
knowledge, work, judgments and capabilities in different forms, allowing the
cycle to continue across sessions without relying on the memory of the chat.

This method is my current answer to this need: not the only possible one, but
the one I am putting to the test and that I offer for discussion.
