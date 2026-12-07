# Siren Secretary

Secretary is Siren's interaction and notification evidence component. It stores
native observations in an append-only PostgreSQL ledger, optionally projects an
evidence graph to Neo4j, and supports durable Restate workflows. IncidentRelay
remains the on-call delivery/action component; an observed receiver invocation
is not provider acceptance, device delivery, human attention, ACK or recovery.

The component runs independently with customer-supplied PostgreSQL, optional
Neo4j/Restate connections and explicit channel configuration. RE8CH and Atlantic
are customers, not runtime dependencies. No hosted Siren API or RE8CH backend
is required by the Secretary read API or native client.

## Read existing evidence

The [Rust `secretary` client](cli/README.md) and Scalar reference use the same
exported OpenAPI contract. The four authenticated read operations cover
interaction observations, topology, discrepancies and resumable event pages.
The API serves `/v1/read/openapi.json` and `/v1/read/scalar`; offline machine
discovery is available from `secretary schema`. Read output is private evidence.
Credentials come from the customer's approved secret system and never from
public configuration. The query token authorizes this instance's scope; it is
not a multi-tenant identity provider.

## Runtime and artifacts

The OCI image is published at `ghcr.io/siren-observer/secretary` with source-bound
provenance and SBOM. The same image runs the API, runtime or optional workers by
selecting their native entrypoint. The default image entrypoint is the Restate
service; the API entrypoint is `uvicorn secretary.api:app --host 0.0.0.0 --port 8081`.
Image references consumed by customers must use the immutable digest from the
verified publication manifest. Native Linux amd64 and arm64 release archives
contain the tested executable, OpenAPI schema, source revision and checksums.

A main source revision is built once per native platform; tag releases promote
those exact attested outputs without rebuilding. PR artifacts are untrusted
test candidates. Validate GitHub build provenance against this repository's
main publish workflow and trusted source revision before installation. Packaging
and consumer deployment have independent evidence: a release is not a customer
installation, service readiness or actual data-read result.

## Configuration and compatibility

Use `SECRETARY_DATABASE_URL` for the ledger and `SECRETARY_QUERY_TOKEN` for the
read API. PostgreSQL schema migration is an explicit customer lifecycle step via
`PostgresLedger(...).migrate()`. Optional services use `RESTATE_INGRESS_URL`,
Neo4j and channel-specific environment settings. Email actions require an
explicit HTTPS `SECRETARY_PUBLIC_BASE_URL`; there is no default customer domain.
`SECRETARY_MESSAGE_ID_DOMAIN`, `SECRETARY_ALERTMANAGER_RUNTIME_ID` and
`SECRETARY_VOICE_RUNTIME_ID` retain customer-specific compatibility identifiers
when upgrading an existing installation. All credential values remain out of Git.

The [source lock](source-lock.json) records the exact extraction revision and
hashes from the prior source. Historical UUID namespace seeds and the schema
advisory-lock name retain their original literals solely for idempotency and
migration compatibility; they do not call or depend on a RE8CH service.

Customer deployment declarations and installation/live reconcile status belong
in [observability-gitops](https://github.com/siren-observer/observability-gitops).
This source repository does not write cluster resources.
