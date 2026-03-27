## Why

The library defines a unified model for namespace-like entities, but it does not yet make organization query behavior explicit enough to implement consistently across GitHub, Gitee, and GitCode. This change narrows that gap with a small, implementation-ready contract focused only on reading organization information.

## What Changes

- Define explicit organization query behavior in the core spec for the unified platform facade.
- Cover read-only organization operations such as fetching an organization by identity and listing organizations visible to the current access context.
- Clarify consistent result semantics for organization query across supported providers.
- Exclude repository access, repository listing, and any create, update, or delete organization operations from this change.

## Capabilities

### New Capabilities
<!-- None -->

### Modified Capabilities
- `core`: Narrow the namespace discovery requirements to explicitly define organization query behavior as a read-only cross-platform capability.

## Impact

Affected artifacts are the core OpenSpec requirements and the corresponding implementation for provider adapters and shared query models that expose organization data. No repository APIs, write operations, or new external dependencies are included in this change.
