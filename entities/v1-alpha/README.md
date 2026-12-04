# Entities (v1-alpha) :  Information System Function

This directory holds the v1-alpha catalogue entries for `dea:InformationSystemFunction`. Each function record is a `function.yaml` that validates against `schemas/entities/information-system-function.v2.json`, accompanied by a 19-section `README.md`.

> **CR-IS-CAT-01 (2026-10-16)**: The catalog is the rename target of `dea-catalog-system-functions`. Existing SF scaffold entries are preserved under the legacy identity. New entries use the canonical `dea:InformationSystemFunction` (class alias `ISF`).

## Structure

Records are organised by functional domain, one directory per domain (ISF-01..ISF-15):

```
entities/v1-alpha/
  index.yaml                                  # catalog index (authoritative listing)
  domains/<domain-slug>/
    index.yaml                                # per-domain index (parent/children links)
    functions/<function-slug>/
      function.yaml                           # machine-readable record (v2 schema)
      README.md                               # 19-section normative documentation
```

Canonical ids follow `dea:information-system-function-<semantic-name>`.

## Population

The catalogue is populated: 644 function records across all 15 functional domains, per CR-IS-CAT-01C (P1-P4 tranches; latest CR-IS-CAT-01C-P4, 2026-11-10, vendor-neutral corroborated population). See [index.yaml](index.yaml) for per-domain counts. Entries are added and maintained per the governance process documented in [CONTRIBUTING.md](../../CONTRIBUTING.md).
