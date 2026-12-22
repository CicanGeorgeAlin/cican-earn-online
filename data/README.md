# Structured catalogue source

The canonical opportunity records live in [opportunities.json](opportunities.json). Each record follows the versioned structure in [../schemas/opportunity.schema.json](../schemas/opportunity.schema.json).

The public website keeps its existing card interface. During the GitHub Pages build, `scripts/build_catalogue.py` validates the structured records against the schema's required fields/enums and checks exact ID parity against:
- `research/catalogue-audit.csv`
- `research/stage3-audit-queue.csv`
- `research/catalogue-migration-parity.csv`

The build script then converts each structured record's `display` object into the legacy card shape consumed by the existing front-end. This is a data-source migration, not a reader/interface redesign.

## Editing rules

1. Edit the structured record in `opportunities.json`, not the generated card array in `index.html`.
2. Preserve each unique ID.
3. Keep the six focus-market evidence statuses separate from broad/global marketing claims.
4. Update the audit register and Stage 3 queue when source evidence changes.
5. Run `python3 scripts/build_catalogue.py` before deployment.
6. Do not remove the parity CSV until a later migration gate replaces it with an equally strict regression test.

The Stage 4 cutover is not complete until the build passes and the deployed page retains all 49 cards, filters, sorting, search and responsive behavior.
