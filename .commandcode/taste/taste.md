# Taste — Command Code

- Prefers consolidating overlapping artifacts into one canonical, correct file (e.g. keep a single template and fix it) instead of maintaining several redundant variants. Confidence: 0.55
- Works inside WSL (Windows host, repos under `/mnt/d/...`) and expects guidance/setup tailored to that environment rather than re-explained each time. Confidence: 0.6
- Prefers git auth set up once, globally at the machine level (e.g. `git config --global` rules like `url.insteadOf`) so all repos on the machine work without per-repo setup and pushes never re-prompt for username/password. Confidence: 0.7
- Uses the vault only by chatting with AI about notes (no SPARQL/formal-ontology consumer), so prefers pragmatic markdown + minimal frontmatter + clean wikilinks over formal SKOS/RDF pipeline work; heavy export/aligner tooling should stay dormant rather than be extended. Confidence: 0.6
