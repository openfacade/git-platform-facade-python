## 1. Core query contract

- [x] 1.1 Identify the existing facade interfaces and shared models that represent namespace-like resources and extend them for read-only organization query.
- [x] 1.2 Add or update the organization query entry points for get-by-identity and list-visible-organizations without introducing repository behavior.
- [x] 1.3 Ensure shared result handling preserves platform identity and distinguishes not found, access restriction, unsupported capability, and provider failure outcomes.

## 2. Provider adapter implementation

- [x] 2.1 Implement organization get-by-identity mapping in each supported provider adapter covered by the library.
- [x] 2.2 Implement visible-organization listing in each supported provider adapter covered by the library.
- [x] 2.3 Normalize provider-specific namespace responses into the canonical namespace resource model and surface unsupported nuances explicitly.

## 3. Verification

- [x] 3.1 Add or update tests for successful organization lookup by identity across the supported providers.
- [x] 3.2 Add or update tests for visible-organization listing and verify that repository data is not implied by the organization query contract.
- [x] 3.3 Add or update tests for not found, access restriction, unsupported capability, and provider failure behavior.
