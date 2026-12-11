"""One module per upstream source. Each exposes `fetch()` (network -> data/raw snapshot)
and `load()` (snapshot -> rows). The rest of the pipeline only ever calls `load()`."""
