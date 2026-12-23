# CR-024 Cross-Catalogue Reference Controls

This directory holds the System Functions catalogue's consumer-owned CR-024
configuration for the Information System Services catalogue.

## Approved ISS snapshot pair

| View | Governance label | Immutable commit |
|---|---|---|
| Historical pin | `snapshot-2026-12-15` | `d06806e6fe2d1083bb90f9727368528476668bc2` |
| Current comparison | `snapshot-2026-12-23` | `7e54586dfb7ff4148d65b561c6707cef9b6660ea` |

The labels are governance traceability identifiers for exact Git revisions.
They are not catalogue releases or Git tags. The declaration adapter reads
`entities/v1-alpha/services/*/*/service.yaml`, uses `id` as identity, and
evaluates `lifecycle_status` and `governance.approval_status` independently.
A new production reference requires both `active` and `approved`.

## Validation

The `validate-cross-catalog-references` workflow:

1. Checks out the consumer repository and a fixed CR-024 validator-tool revision.
2. Validates the consumer-owned pin manifest against the central portfolio and
   adoption registers.
3. Fetches both ISS snapshots by full commit SHA and verifies each checkout.
4. Scans the consumer catalogue for normative `catalog_ref` blocks and resolves
   any such references against the historical and current ISS snapshots.
5. Publishes preflight and consumer reports as a workflow artifact.

The governance validator is checked out at
`0a37da46d796e8c332e82f6eaf18267d6954ab44`. Updating this tool revision is an
explicit maintenance action, not a moving-branch dependency.

The current System Functions baseline has no CR-024 `catalog_ref` blocks.
A zero-reference scan therefore establishes clean consumer-side configuration
and snapshot preparation, but does not claim that a production ISS reference
has been exercised or accepted. A future reference must resolve at the pinned
revision and pass the active + approved gate; current-snapshot changes trigger
continued-use reassessment without changing rooted identity.
