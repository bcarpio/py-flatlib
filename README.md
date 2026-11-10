# py-flatlib

A minimal **flat-layout** Python library used to verify zero-config library
discovery in the OutcomeOps code-map / symbol-graph pipeline.

- Package `flatlib/` sits at the repo root (no `src/` directory).
- `.outcomeops.yaml` deliberately sets **no** `source_roots`.

The platform should still discover `flatlib` as a source-module and extract its
symbols (`flatlib.mathx.add`, `flatlib.mathx.multiply`, `flatlib.core.compute`)
with no configuration override.
