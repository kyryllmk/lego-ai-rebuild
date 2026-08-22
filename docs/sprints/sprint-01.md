# Sprint 1 - Inventory Retrieval

Sprint 1 has exactly one primary goal:

> Given a LEGO set number, retrieve and normalize its inventory.

The working demo should conceptually look like:

```text
$ <future-command> 42151

Set: 42151
Parts: ...

Part ID     Color       Quantity
-------     -----       --------
...
```

The CLI command does not need to exist yet.

## I Implement

These tasks emphasize developer learning:

- understand the Rebrickable API endpoints required
- inspect example API responses
- design the first normalized inventory data model
- understand how pagination works
- reason about API errors and edge cases
- review and understand all API client code before merging

Do not solve the data model before this research happens.

## We Design Together

These remain explicit design decisions:

- normalized `Part` / inventory representation
- distinction between LEGO design ID, element ID, color ID, and related IDs
- caching approach
- API error model
- handling spare parts
- handling pagination
- information to retain for future geometry work

## AI / Codex Implements

Lower-learning-value work that Codex can implement after the design is reviewed:

- HTTP client boilerplate after endpoint behavior is understood
- repetitive response parsing after schemas are defined
- fixture generation
- CLI boilerplate after interface is designed
- test scaffolding
- documentation cleanup
- CI maintenance

## Suggested Backlog

### LEG-001 - Investigate Rebrickable set inventory API

Owner: Developer

Goal: Understand the relevant API endpoint, authentication, pagination, and
response structure.

Acceptance criteria:

- endpoint documented
- authentication understood
- relevant response fields identified
- pagination behavior documented
- one example response inspected

Do not implement the API client as part of this issue.

### LEG-002 - Design normalized inventory model

Owner: Developer + AI

Dependencies: LEG-001

Acceptance criteria:

- required fields defined
- future geometry needs considered
- Rebrickable-specific data separated from internal representation where appropriate
- decision documented

Do not implement a complex universal LEGO model. Only design what Sprint 1 needs
while keeping future extension possible.

### LEG-003 - Implement Rebrickable API client

Owner: AI/Codex after developer review of design

Dependencies:

- LEG-001
- LEG-002

Acceptance criteria:

- API key loaded securely
- API request implemented
- pagination handled
- useful errors returned
- tests written with mocked responses
- no real API request required in unit tests

### LEG-004 - Normalize inventory response

Owner: Developer first, Codex may assist afterward

Dependencies:

- LEG-002
- LEG-003

Acceptance criteria:

- API response converted to internal representation
- quantities preserved
- colors preserved
- duplicate entries handled intentionally
- tests cover representative cases

### LEG-005 - Add inventory caching

Owner: Developer + Codex

Dependencies:

- LEG-003
- LEG-004

Keep caching intentionally simple. Prefer local file-based caching unless
requirements justify something else.

### LEG-006 - Create inventory CLI demo

Owner: AI/Codex

Dependencies:

- LEG-003
- LEG-004

Acceptance criteria:

- user can provide a LEGO set ID and inspect normalized inventory
- CLI remains minimal

### LEG-007 - Add Sprint 1 integration tests

Owner: Developer + Codex

Dependencies:

- LEG-003
- LEG-004
- LEG-006

Acceptance criteria:

- successful set retrieval path tested using mocks/fixtures
- invalid set handled
- missing API key handled
- pagination tested
- malformed or failed API response handled sensibly
