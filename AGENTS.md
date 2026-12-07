# Siren Secretary product source

- This repository owns Secretary application, API, OpenAPI/Scalar and component Rust client source and releases.
- RE8CH and Atlantic are customers. Do not add their topology, namespace manifests, identity bindings, credentials or telemetry here.
- Start task work from current origin/main in an Issue-specific codex/* worktree; keep the base checkout clean.
- Use signed commits and PRs. Pin deployed artifacts by immutable digest; build once per source/build configuration and reuse that digest.
- Never read or emit credential values. Tests use synthetic identities and local TLS.
- Preserve historical ledger/idempotency keys during extraction and compatibility upgrades. A customer-free product name does not justify rekeying old evidence.
- Native runtime consumer repositories remain the sole cluster writers until a separately reviewed authority handoff. A build or release does not prove installation, notification delivery or ACK.
- Publish only privacy-safe coarse customer claims; source references and declared configuration do not establish live health.
