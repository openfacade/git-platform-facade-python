## Context

`git-platform-facade-python` already defines a canonical namespace-like model in the `core` spec, but the organization query path is still too implicit to guide implementation. This change needs a small design because the read-only query surface must work consistently across GitHub, Gitee, and GitCode while preserving provider-specific identity and error semantics.

## Goals / Non-Goals

**Goals:**
- Define a minimal read-only organization query surface for the unified facade.
- Reuse the existing canonical namespace model rather than introducing a separate organization-only resource type.
- Make provider differences visible through normalized result semantics for success, not found, access restriction, and provider failure.
- Keep the change narrow enough to implement immediately after the spec delta and tasks are written.

**Non-Goals:**
- Repository lookup, repository listing, or any repository metadata behavior.
- Create, update, delete, or membership-management operations for organizations.
- Broad redesign of the library's abstraction surface beyond the organization query path.

## Decisions

### Treat organization query as a specialization of existing namespace access

The implementation should build on the current canonical namespace model and tighten it around organization-like entities. This avoids duplicating resource concepts and keeps the change aligned with the existing `core` capability.

Alternative considered: introduce a new top-level organization capability and resource model.
This was rejected because the current spec already treats organization-like entities as namespace-like resources, and splitting them now would add new abstraction surface without clear benefit.

### Limit the initial query surface to get-by-identity and list-visible-organizations

The implementation should support two read operations: fetching a single organization by provider-recognized identity and listing organizations visible in the current access context. These operations match the proposal and provide a complete first slice for organization query without pulling in repository behavior.

Alternative considered: include related repository enumeration under organization query.
This was rejected because it would expand the contract into repository semantics and make the first implementation less clear.

### Preserve provider identity and explicit failure modes

Returned organization resources should retain platform identity and provider-scoped identifiers. Query results should distinguish not found, access restriction, unsupported capability, and operational failure rather than collapsing them into a generic error path.

Alternative considered: normalize all unsuccessful reads into a single absence result.
This was rejected because it would conflict with the existing core error semantics and hide important provider behavior from consumers.

## Risks / Trade-offs

- [Provider namespace models do not align perfectly with "organization"] -> Mitigation: keep the contract centered on canonical namespace-like resources and document unsupported or ambiguous provider behavior explicitly.
- [A minimal query surface may need extension soon after implementation] -> Mitigation: limit this change to the two read operations and use later changes for repository or mutation workflows.
- [Provider APIs may expose different identifier shapes] -> Mitigation: define query behavior around provider-recognized identity while preserving canonical result semantics.
