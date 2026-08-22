# Roadmap

This roadmap covers the first 6-8 weeks at a high level. Dates, sprint
boundaries, and technical choices are experimental and should change based on
what is learned from inventory, geometry, and connection research.

## Week 1 - Inventory Retrieval

Demo:

```text
Enter LEGO set -> retrieve and display normalized inventory.
```

Focus:

- REST API
- HTTP
- JSON
- API error handling
- normalization
- caching basics
- tests

## Week 2 - LEGO Representation

Demo:

```text
Represent a small supported subset of LEGO pieces and inspect their connection points.
```

Focus:

- data modeling
- coordinates
- orientation
- connection-point representation

The final connection model is not decided yet. It must be researched and
designed.

## Week 3 - Connection & Placement Validation

Demo:

```text
Place two supported pieces and determine whether the placement is legal.
```

Focus:

- transformations
- coordinates
- connection compatibility
- occupancy
- basic collision detection

## Week 4 - Procedural Structure Generation

Demo:

```text
Generate a small structure that passes current validators.
```

Focus:

- algorithmic generation
- search
- graph structures
- validation loops

## Week 5 - Simple Vehicle Generator

Demo:

```text
Generate a small original vehicle from a limited inventory.
```

Focus:

- model templates vs procedural search
- symmetry
- wheels
- simple design constraints

## Week 6 - Design Specification / AI Layer

Demo:

```text
Convert a natural-language request into a structured design specification.
```

Example:

```text
category: vehicle
style: futuristic
wheel_count: 6
size: small
symmetry: preferred
```

AI must not bypass deterministic validation.

## Week 7 - Constrained Generation

Demo:

```text
Generate candidate -> validate -> revise or retry.
```

Investigate:

- search
- CSP
- optimization
- procedural generation
- LLM-guided generation

Do not pre-decide that an LLM is the best generator.

## Week 8 - 3D Representation / Evaluation

Possible demo:

```text
Export a valid generated structure into a machine-readable LEGO-compatible representation.
```

Investigate:

- LDraw
- BrickLink Studio formats
- custom representation

Begin benchmark and evaluation work. Later weeks are likely to change based on
results from geometry and connection experiments.

## Explicit Non-Goals for Sprint 0 / Sprint 1

- AI model integration
- MOC generation
- LEGO geometry
- connection validation
- collision detection
- structural physics
- 3D rendering
- LDraw export
- Studio export
- building instructions
- web frontend
- mobile app
- authentication
- user accounts
- cloud infrastructure
- microservices
- vector databases
- Unreal Engine

## Sprint 1

Sprint 1 has exactly one primary goal:

> Given a LEGO set number, retrieve and normalize its inventory.

The end-of-sprint demo should conceptually look like:

```text
$ <future-command> 42151

Set: 42151
Parts: ...

Part ID     Color       Quantity
-------     -----       --------
...
```

The exact command is intentionally not implemented during Sprint 0.
