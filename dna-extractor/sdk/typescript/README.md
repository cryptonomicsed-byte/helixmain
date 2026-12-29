# @nostlink/dna-extractor-sdk (stub)

Types + runtime guards mirroring the Python emitter's JSON:
`Claim`, `ClaimsDocument`, `Conflict`, `PrimaryPick`, `GatherGate`,
`CoverageReport`, `CardFrontmatter`, `DecisionRequest/Result`,
`CardDiff`, `FreshnessReport`, and the `DnaExtractorClient` MCP tool
surface. Transport is not bundled — call `dna-mcp` over stdio JSON-RPC
or read `claims.json`/`coverage.json` files directly.

Runtime-verified 2026-12-25 with Node 24 type-stripping against real
`claims.json` files (guards accept both, reject junk). `tsc` build
(`npm run build`) needs TypeScript installed; not vendored.
