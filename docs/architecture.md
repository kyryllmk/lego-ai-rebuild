# Architecture

LEGO-AI-Rebuild is an experimental project for generating original LEGO models
from a user's available pieces. The architecture is intentionally conceptual at
this stage. Sprint 0 creates the development foundation; Sprint 1 focuses only
on retrieving and normalizing LEGO set inventories.

## Core Philosophy

```text
AI proposes.
Algorithms verify.
```

AI may eventually help interpret requests, suggest structures, and guide search.
Deterministic software must enforce inventory limits, physical constraints, and
valid output. An AI-generated model is never considered physically valid by
default.

## Eventual Layers

```text
External LEGO Data
        |
Inventory Layer
        |
Internal LEGO Representation
        |
Generation / Planning
        |
Deterministic Validation
        |
3D Representation
        |
Instruction Generation
```

## AI Responsibilities

Future AI-assisted components may help with:

- interpreting user requests
- generating design specifications
- suggesting high-level structures
- guiding search

These responsibilities remain advisory. They must not bypass validation.

## Deterministic Responsibilities

Future deterministic systems are expected to verify:

- inventory quantities
- legal LEGO connections
- orientation validity
- coordinates
- occupied space
- collisions
- model connectivity
- assembly validity
- structural checks

The details of these systems are deliberately undecided until the relevant
research and experiments happen.

## What We Are Deliberately Not Building Yet

- AI generator
- LEGO geometry engine
- connection engine
- collision detection
- structural simulation
- frontend
- microservices
- databases
- Unreal Engine integration
